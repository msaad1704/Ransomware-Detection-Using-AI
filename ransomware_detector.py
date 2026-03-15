import joblib
import pandas as pd
import datetime

# load trained model and feature list
model = joblib.load("ransomware_model.pkl")
features = joblib.load("feature_list.pkl")


def detect_ransomware(sample):

    df = pd.DataFrame([sample], columns=features)

    prediction = model.predict(df)

    if prediction[0] == 1:

        print("⚠ Ransomware detected")
        print("🚨 system may be under ransomware attack")
        print("check threat_log.txt for details")

        with open("threat_log.txt", "a") as f:
            f.write("ransomware detected at " + str(datetime.datetime.now()) + "\n")

    else:
        print("system safe")



if __name__ == "__main__":

    import pandas as pd

    data = pd.read_csv("dataset1.csv")

    ransomware_sample = data[data["type_label"] == 1].iloc[0]

    sample = ransomware_sample.drop(
        ["sample_id", "sample_type", "family_label", "type_label"]
    ).tolist()

    detect_ransomware(sample)
