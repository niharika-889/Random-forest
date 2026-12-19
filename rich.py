# Sample profile and classification logic for the "Rich" class (Class 1)

rich_sample_data = {
    "income": 150000,
    "savings": 85000,
    "credit_score": 790,
    "assets_owned": 3,
    "label": 1,  # 1 = Rich
}


def evaluate_rich_profile(data):
    if data["income"] > 100000 and data["savings"] > 50000:
        return "Classification: Rich (Class 1)"
    return "Classification: Does not match Rich profile"


if __name__ == "__main__":
    print("Evaluating sample profile:", rich_sample_data)
    print(evaluate_rich_profile(rich_sample_data))
