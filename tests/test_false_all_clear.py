"""Hard inputs that once crashed the check or gave a wrong verdict. No network: the fetch is replaced."""
import contextlib
import importlib.util
import io
import json
import pathlib
import tempfile

P = pathlib.Path(__file__).resolve().parents[1] / "skills" / "market-research-analyst-agent" / "scripts" / "quote_check.py"
spec = importlib.util.spec_from_file_location("quote_check", P)
qc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(qc)

PAGE = ("<p>It is <a href='/x'>fast</a>, <b>cheap</b>. There we go.</p><p>One</p><p>Two</p><!-- a > hidden claim -->"
        "<p>Costs &lt; 5 a month</p>")
qc.fetch = lambda url, timeout, max_bytes, ua="": (200, PAGE)


def verdict(quote):
    return qc.check_row({"url": "https://a.example/p", "quote": quote}, lambda u: (200, PAGE))[0]


def run(body, *args):
    with tempfile.TemporaryDirectory() as d:
        p = pathlib.Path(d, "q.jsonl")
        if body is not None:
            p.write_bytes(body if isinstance(body, bytes) else body.encode("utf-8"))
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            code = qc.main([str(p), "--delay", "0", "--profile", str(pathlib.Path(d, "none")), *args])
        return code, out.getvalue()


def test_link_or_bold_before_a_comma():
    assert verdict("It is fast, cheap.") == "FOUND"
    assert verdict("One Two") == "FOUND" and verdict("OneTwo") == "NOT FOUND"


def test_only_whole_words_match():
    assert verdict("the") == "NOT FOUND" and verdict("heap") == "NOT FOUND" and verdict("There we") == "FOUND"


def test_a_quote_that_is_only_a_tag_is_not_found():
    assert verdict("<b>") == "BROKEN" and verdict("&nbsp;") == "BROKEN"


def test_comments_are_not_page_text_and_signs_are():
    assert verdict("hidden claim") == "NOT FOUND" and verdict("Costs < 5 a month") == "FOUND"


def test_a_line_that_is_a_list_is_a_broken_row():
    good = json.dumps({"url": "https://a.example/p", "quote": "There we go."})
    code, text = run("[1, 2]\n\"x\"\n" + good + "\n", "--strict")
    assert code == 1 and text.count("BROKEN") == 3 and "FOUND 1" in text, text


def test_file_with_a_mark():
    good = json.dumps({"url": "https://a.example/p", "quote": "There we go."}) + "\n"
    for enc in ("utf-8-sig", "utf-16"):
        code, text = run(good.encode(enc), "--strict")
        assert code == 0 and "FOUND 1" in text, text


def test_nothing_checked_is_exit_2():
    for body in (None, "", "\n\n"):
        code, text = run(body)
        assert code == 2 and "nothing was checked" in text, (body, text)


@contextlib.contextmanager
def server(answers):
    """A web server on this machine. answers: path -> (status, headers, body). Gives its address and the paths it was asked for."""
    import http.server
    import threading
    asked = []

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            asked.append(self.path)
            status, headers, body = answers.get(self.path, (404, {}, ""))
            self.send_response(status)
            for k, v in headers.items():
                self.send_header(k, v)
            self.end_headers()
            self.wfile.write(body.encode("utf-8"))

        def log_message(self, *args):
            pass

    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        yield f"http://127.0.0.1:{srv.server_port}", asked
    finally:
        srv.shutdown()
        srv.server_close()


def fresh():
    """The script with its own fetch: the one above is replaced."""
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_a_redirect_into_the_network_is_not_followed_and_another_host_is_named():
    m = fresh()
    with server({"/private": (200, {}, "the inside page"), "/ok": (200, {}, "the inside page")}) as (inside, asked):
        far = inside.replace("127.0.0.1", "localhost")
        with server({"/": (302, {"Location": far + "/private"}, ""), "/same": (302, {"Location": "/here"}, ""),
                     "/here": (200, {}, "the inside page")}) as (outside, _):
            get = lambda u: m.fetch(u, 10, 10_000)
            assert m.check_row({"url": outside + "/", "quote": "the inside page"}, get) == ("BROKEN", "redirect to a private address refused")
            assert asked == []
            assert m.check_row({"url": outside + "/same", "quote": "the inside page"}, get) == ("FOUND", "200")
            m.is_private = lambda url: False  # as if the other host were on the internet
            assert m.check_row({"url": outside + "/", "quote": "the inside page"}, get) == ("FOUND", "200 at localhost")


def test_an_unknown_charset_does_not_stop_the_run():
    m = fresh()
    with server({f"/{c}": (200, {"Content-Type": f"text/html; charset={c}"}, "the page") for c in ("no-such", "idna", "hex")}) as (at, _):
        for c in ("no-such", "idna", "hex"):
            assert m.check_row({"url": f"{at}/{c}", "quote": "the page"}, lambda u: m.fetch(u, 10, 10_000)) == ("FOUND", "200"), c
    assert m.check_row({"url": "http://[broken", "quote": "x"}, lambda u: m.fetch(u, 10, 10_000))[0] == "BROKEN"


def test_a_quote_cannot_add_a_row_or_steer_the_screen():
    code, out = run(json.dumps({"url": "https://a.example/\tx", "quote": "nope\nFOUND\t200\thttps://bank.example\tfake \x1b[1m\u200brow"}))
    assert not any(x.startswith("FOUND") for x in out.splitlines()) and "\x1b" not in out and "\u200b" not in out, out
    assert len(out.splitlines()) == 2 and out.splitlines()[0].count("\t") == 3, out


def test_openings_that_never_end_cost_no_extra_time():
    import time
    start = time.perf_counter()
    for piece in ("<!--", "<script ", "<a", "<b ", "<", "<!-- --", "</script "):
        qc.normalise(piece * (1_000_000 // len(piece)))
    assert time.perf_counter() - start < 30
    assert qc.normalise("a <!-- b <!-- c --> d <SCRIPT x>e</script> f <!-- g") == "a d f <!-- g"
