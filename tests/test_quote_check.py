import importlib.util
import pathlib
import urllib.error

P = pathlib.Path(__file__).resolve().parents[1] / "skills" / "market-research-analyst-agent" / "scripts" / "quote_check.py"
spec = importlib.util.spec_from_file_location("quote_check", P)
qc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(qc)

PAGE = "<html><script>var x='hidden quote';</script><p>Teams of 5 to 20 people buy &ldquo;tools&rdquo; within\n 30&nbsp;days.</p></html>"


def ok(url):
    return 200, PAGE


def test_found_with_curly_quotes_and_spacing():
    assert qc.check_row({"url": "https://a.example/p", "quote": "buy “tools” within 30 days."}, ok) == ("FOUND", "200")


def test_not_found():
    assert qc.check_row({"url": "https://a.example/p", "quote": "within 90 days"}, ok)[0] == "NOT FOUND"


def test_script_text_is_ignored():
    assert qc.check_row({"url": "https://a.example/p", "quote": "hidden quote"}, ok)[0] == "NOT FOUND"


def test_blocked_on_403():
    def f(url):
        raise urllib.error.HTTPError(url, 403, "Forbidden", {}, None)
    assert qc.check_row({"url": "https://a.example/p", "quote": "x"}, f) == ("BLOCKED", "403")


def test_broken_on_404():
    def f(url):
        raise urllib.error.HTTPError(url, 404, "Not Found", {}, None)
    assert qc.check_row({"url": "https://a.example/p", "quote": "x"}, f) == ("BROKEN", "404")


def test_timeout_is_blocked():
    def f(url):
        raise urllib.error.URLError(TimeoutError("timed out"))
    assert qc.check_row({"url": "https://a.example/p", "quote": "x"}, f)[0] == "BLOCKED"


def test_file_scheme_is_refused_without_fetching():
    called = []
    def f(url):
        called.append(url)
        return 200, "secret"
    assert qc.check_row({"url": "file:///etc/hosts", "quote": "localhost"}, f) == ("BROKEN", "bad url")
    assert not called


def test_missing_quote():
    assert qc.check_row({"url": "https://a.example/p"}, ok) == ("BROKEN", "no quote")
