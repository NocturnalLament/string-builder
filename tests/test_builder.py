from string_builder.builder import StringBuilder

def test_builder_normal():
    s = StringBuilder()
    s / "Hello" / "World"
    s = s.render()
    assert s == "HelloWorld"

def test_div():
    s = StringBuilder()
    s / "Hello" / "World"
    assert str(s) == "HelloWorld"

def test_rdiv():
    s = StringBuilder()
    "Hi" / s
    assert str(s) == "Hi"

def test_builder_space():
    s = StringBuilder()
    s / "Hello" / "World"
    s = s.render(" ")
    assert s == "Hello World"