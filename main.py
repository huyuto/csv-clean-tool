import os
import pandas as pd


def load_csv(file_path):
    """CSVファイルを読み込む"""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"ファイルが見つかりません: {file_path}")
    return pd.read_csv(file_path)


def validate_columns(df, required_columns):
    """必要な列があるか確認する"""
    missing_columns = [col for col in required_columns if col not in df.columns]
    if missing_columns:
        raise ValueError(f"必要な列が不足しています: {missing_columns}")


def clean_data(df):
    """データを整理する"""
    required_columns = ["id", "name", "price", "stock", "category"]
    validate_columns(df, required_columns)

    df = df[df["price"] != 0]
    df = df.dropna(subset=["stock"])
    df = df[["id", "name", "category", "price", "stock"]]
    return df


def save_csv(df, output_path):
    """CSVファイルを保存する"""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)


def main():
    input_path = "data/sample.csv"
    output_path = "output/cleaned_sample.csv"

    try:
        df = load_csv(input_path)
        cleaned_df = clean_data(df)
        save_csv(cleaned_df, output_path)

        print("CSVの整理が完了しました。")
        print(cleaned_df)

    except Exception as e:
        print("エラーが発生しました。")
        print(e)


if __name__ == "__main__":
    main()