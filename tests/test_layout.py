import pymupdf

from media_agent.layout import _line_text, page_text

LEFT = ("Hindi films earned 42 percent of the box office this year. Families returned to theatres "
        "in smaller towns, and weekend shows filled faster than before.")
RIGHT = ("Streaming platforms added 16 million paid plans in the same period. Viewers in large "
         "cities watched more series on connected television sets at home.")
THIRD = ("Regional channels kept 55 percent of all television viewing time. Advertisers moved "
         "part of their budgets to short video and live events instead.")


def new_page():
    return pymupdf.open().new_page(width=600, height=800)


def words(text):
    return " ".join(text.split())


def test_two_columns_under_a_heading_are_not_mixed():
    page = new_page()
    page.insert_text((40, 60), "Two trends that shaped the media sector during this fictional year", fontsize=16)
    page.insert_textbox((40, 100, 280, 400), LEFT, fontsize=10)
    page.insert_textbox((320, 100, 560, 400), RIGHT, fontsize=10)
    assert LEFT not in words(page.get_text("text", sort=True))      # the problem this module fixes
    out = words(page_text(page))
    assert LEFT in out and RIGHT in out
    assert out.index("Two trends") < out.index(LEFT) < out.index(RIGHT)


def test_three_columns_are_read_one_after_another():
    page = new_page()
    for i, text in enumerate((LEFT, RIGHT, THIRD)):
        page.insert_textbox((30 + 190 * i, 100, 190 + 190 * i, 500), text, fontsize=9)
    out = words(page_text(page))
    assert out == words(f"{LEFT} {RIGHT} {THIRD}")


def test_table_rows_keep_each_number_next_to_its_label():
    page = new_page()
    for i, (name, y1, y2) in enumerate([("Television", "617", "590"), ("Digital media", "1,110", "1,290"),
                                        ("Filmed entertainment", "187", "201"), ("Live events", "101", "145")]):
        for x, cell in ((40, name), (300, y1), (450, y2)):
            page.insert_text((x, 100 + 20 * i), cell, fontsize=10)
    assert "Digital media 1,110 1,290" in page_text(page)


def test_text_beside_a_chart_is_not_mixed_with_its_labels():
    page = new_page()
    page.insert_textbox((40, 100, 280, 400), f"{LEFT} {RIGHT}", fontsize=10)
    for i, label in enumerate(["Live events 44%", "Digital 30%", "Radio -7%", "Television -9%"]):
        page.insert_text((360, 109 + 17 * i), label, fontsize=9)
    assert f"{LEFT} {RIGHT}" in words(page_text(page))


def test_long_table_labels_stay_with_their_numbers():
    page = new_page()
    for i, label in enumerate(["Advertising revenue of digital media", "Subscription revenue of television",
                               "Income from theatrical film releases", "Tickets sold for organised live events"]):
        page.insert_text((40, 100 + 20 * i), label, fontsize=10)
        page.insert_text((400, 100 + 20 * i), str(110 + i), fontsize=10)
    assert "Subscription revenue of television 111" in page_text(page)


def test_footnote_marks_do_not_change_numbers():
    page = new_page()
    page.insert_htmlbox((40, 40, 500, 200), "<p>The league will start in 2025<sup>62</sup> with 8 teams.</p>")
    assert "62" in page.get_text("text")
    assert "in 2025 with 8 teams" in words(page_text(page))


def test_full_size_raised_numbers_are_chart_labels():
    label = [{"text": "320", "size": 10, "flags": 20}, {"text": "321", "size": 10, "flags": 21}]
    assert _line_text(label) == "320 321"


def test_shadowed_heading_is_kept_once():
    page = new_page()
    page.insert_text((40, 60), "Lights, camera, revolution!", fontsize=20)
    page.insert_text((41, 61), "Lights, camera, revolution!", fontsize=20)
    assert page_text(page) == "Lights, camera, revolution!"
