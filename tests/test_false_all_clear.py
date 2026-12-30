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
