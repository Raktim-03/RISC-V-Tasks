def test_normalization():
    tag = "rv_zba"
    assert tag.replace("rv_","").lower() == "zba"

def test_set_comparison():
    json_ext = {"i", "m", "zba"}
    manual_ext = {"i", "m", "zicsr"}

    matched = json_ext & manual_ext
    assert matched == {"i","m"}
