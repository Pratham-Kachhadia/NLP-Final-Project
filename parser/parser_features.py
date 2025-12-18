def extract_features(parse_tree, parse_score):
    features = {}
    features["parse_score"] = parse_score
    features["tree_depth"] = parse_tree.count("(")
    return features
