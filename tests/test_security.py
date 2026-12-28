import pytest

from disclosure import sec

ACC = "0000320193-26-000001"


@pytest.mark.parametrize("name", ["", "aapl-20260926.htm", "xslF345X06/form4.xml", "R2.htm", f"{ACC}-index.htm"])
def test_archive_url_allows_filing_documents(name):
    assert sec.archive_url(320193, ACC, name).endswith("/320193/000032019326000001/" + name)


@pytest.mark.parametrize("name", ["../x.htm", "a/../../b", "/etc", "a?b=c", "a#b", "%2e%2e/x", "https://example.com/x", "a\\b", "a/"])
def test_archive_url_refuses_paths_outside_the_filing(name):
    with pytest.raises(sec.NotFound):
        sec.archive_url(320193, ACC, name)


@pytest.mark.parametrize("acc", ["..", "0000320193-26-000001/..", "123", "0000320193-26-0000012"])
def test_archive_url_refuses_bad_accessions(acc):
    with pytest.raises(sec.NotFound):
        sec.archive_url(320193, acc, "a.htm")


def test_xml_entities_are_not_expanded(tmp_path):
    secret = tmp_path / "secret.txt"
    secret.write_text("top-secret")
    raw = f'<!DOCTYPE a [<!ENTITY x SYSTEM "{secret.as_uri()}"><!ENTITY y "boom">]><a><b>&x;</b><c>&y;</c><d>R&amp;D &#169;</d></a>'.encode()
    root = sec.xml(raw, recover=True)
    assert "top-secret" not in "".join(root.itertext()) and "boom" not in (root.findtext("c") or "")
    assert root.findtext("d") == "R&D ©"
