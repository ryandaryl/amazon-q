import json
import os
from collections import defaultdict

"""Extract sentences and search terms from raw JSON data.

JSON data must include the following structure:

{
    "search_data": [
        {
            "word_list": ["Daniel", "Andrews"]
        },
        {
            "word_list": ["Labor"]
        },
    ],
    "sentence": "Labor Leader Daniel Andrews and Premier Ted Baillieu."
}
"""

in_directory = "data/raw_json"
out_directory = "data/txt"
file_names = os.listdir(in_directory)
search_term_count = defaultdict(int)
for file_name in file_names:
    match_type = "mismatch" if "mismatch" in file_name else "match"
    sentence_dicts = json.load(open(f"{in_directory}/{file_name}"))
    for i, sentence_dict in enumerate(sentence_dicts):
        # Extract word lists from `search_data`
        search_term_parts = [data["word_list"] for data in sentence_dict["search_data"]]
        search_terms = tuple(sum(search_term_parts, []))
        # Add the match type ("match" or "mismatch"), and "+" as a delimiter between search terms
        out_file_name = (
            "_".join(
                [match_type]
                + search_term_parts[0]
                + ["+"]
                + search_term_parts[1]
                + [str(search_term_count[search_terms])]
            )
            + ".txt"
        )

        open(f"{out_directory}/{out_file_name}", "w").write(sentence_dict["sentence"])
        search_term_count[search_terms] += 1
