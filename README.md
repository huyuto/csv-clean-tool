# CSV Clean Tool

CSVファイルを自動で整理するPythonツールです。

## 概要
このツールは、CSVデータの前処理を自動化するためのものです。  
不要な行の削除や、列の整理を行い、整形されたCSVを出力します。

## できること
- price が 0 の行を削除
- stock が欠損している行を削除
- 必要な列のみを指定した順番で整理
- 整理後のCSVを output フォルダに保存

## 使用技術
- Python
- pandas

## 実行方法
python main.py

## 入力データ例
id,name,price,stock,category
1,Apple,150,10,Fruit
2,Banana,0,20,Fruit
3,Carrot,120,15,Vegetable
4,Donut,0,8,Sweets
5,Egg,300,,Food
6,Fish,500,12,Food

## 出力データ例
id,name,category,price,stock
1,Apple,Fruit,150,10.0
3,Carrot,Vegetable,120,15.0
6,Fish,Food,500,12.0

※ pandasの仕様により、欠損値を含む列はfloat型となるため、小数表示されます。