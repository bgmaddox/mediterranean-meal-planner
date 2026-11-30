"""Recipe-card ingredient groups (shopping.recipe_group), used by the PDF.

Pins the names a substring matcher gets wrong: "black pepper" is not produce,
"peanut butter" is not a pea, "no-salt-added chickpeas" are not salt.
"""
import pytest

import shopping


@pytest.mark.parametrize("name, group", [
    ("skin-on salmon fillets", "Protein"),
    ("93% lean ground beef", "Protein"),
    ("no-salt-added canned chickpeas", "Protein"),
    ("green lentils", "Protein"),
    ("leftover miso-ginger chicken", "Protein"),
    ("green beans", "Produce"),
    ("garlic", "Produce"),
    ("yellow onion", "Produce"),
    ("red bell pepper", "Produce"),
    ("cauliflower rice (fresh or frozen)", "Produce"),
    ("plain nonfat Greek yogurt", "Dairy"),
    ("feta cheese (block)", "Dairy"),
    ("coarse bulgur wheat", "Grains"),
    ("frozen brown rice (microwavable)", "Grains"),
    ("cheese tortellini", "Grains"),
    ("black pepper", "Pantry"),
    ("red pepper flakes", "Pantry"),
    ("natural peanut butter (unsweetened)", "Pantry"),
    ("avocado oil", "Pantry"),
    ("low sodium chicken broth", "Pantry"),
    ("kosher salt", "Pantry"),
    ("ground cumin", "Pantry"),
    ("unsalted dry-roasted peanuts", "Pantry"),
])
def test_recipe_group(name, group):
    assert shopping.recipe_group(name) == group


def test_group_ingredients_keeps_recipe_order_and_drops_empty_groups():
    ings = [{"name": n} for n in ["kosher salt", "lemon", "cod fillets", "parsley"]]
    groups = shopping.group_ingredients(ings)
    assert [g for g, _ in groups] == ["Protein", "Produce", "Pantry"]
    assert [i["name"] for i in groups[1][1]] == ["lemon", "parsley"]


def test_pdf_labels_groups_only_when_there_is_more_than_one():
    import pdf_render
    mixed = pdf_render._ingredient_list([{"name": "cod"}, {"name": "lemon"}])
    assert mixed.count("pr-ing-group") == 2
    single = pdf_render._ingredient_list([{"name": "lemon"}, {"name": "parsley"}])
    assert "pr-ing-group" not in single
