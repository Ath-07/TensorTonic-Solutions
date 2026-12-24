def create_nsp_pairs(documents: list, pair_specs: list) -> list:
    """
    Returns sentence_a, sentence_b, and is_next dictionaries in a list.
    """
    ans = []

    for spec in pair_specs:
        doc_a = spec['doc_a']
        doc_b = spec['doc_b']
        sent_a = spec['sent_a']
        sent_b = spec['sent_b']

        sentence_a = documents[doc_a][sent_a]
        sentence_b = documents[doc_b][sent_b]

        is_next = int(doc_a == doc_b and sent_b == sent_a + 1)

        ans.append({
            "sentence_a": sentence_a,
            "sentence_b": sentence_b,
            "is_next": is_next
        })

    return ans
    pass