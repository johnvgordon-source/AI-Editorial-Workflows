"""Synthetic portfolio demonstration; not a production integration."""
def next_step(item):
    for gate in ("brief","sources_checked","rights_checked","human_approved"):
        if not item.get(gate):
            return gate
    return "eligible_for_publication"
if __name__ == "__main__":
    assert next_step({"brief":True,"sources_checked":True})=="rights_checked"
    assert next_step(dict.fromkeys(("brief","sources_checked","rights_checked","human_approved"),True))=="eligible_for_publication"
    print("Editorial gates passed")
