# Sample profile and classification logic for the "Poor" class (Class 0)

poor_sample_data = {
    "income": 18000,
    "savings": 500,
    "credit_score": 580,
    "assets_owned": 0,
    "label": 0,  # 0 = Poor
}


def evaluate_poor_profile(data):
    if data["income"] < 25000 and data["savings"] < 2000:
        return "Classification: Poor (Class 0)"
    return "Classification: Does not match Poor profile"


if __name__ == "__main__":
    print("Evaluating sample profile:", poor_sample_data)
    print(evaluate_poor_profile(poor_sample_data))
