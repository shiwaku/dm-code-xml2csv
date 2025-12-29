import csv
import urllib.request
import xml.etree.ElementTree as ET

# 3D都市モデル導入のためのガイドブック-公共測量標準図式で使用するコードリストと列挙型
# https://www.mlit.go.jp/plateau/file/libraries/doc/plateau_doc_0001_ver05.pdf#page=1243
url = "https://www.geospatial.jp/iur/codelists/3.2/Common_dmCode.xml"

# XML取得
xml_bytes = urllib.request.urlopen(url).read()
root = ET.fromstring(xml_bytes)

rows = []

# XML内の gml:Definition をすべて取得（{*} で名前空間を無視）
for definition in root.findall(".//{*}Definition"):
    # このXMLでは code は gml:name（※identifierではない）
    code = definition.findtext("./{*}name", default="").strip()
    # 説明は gml:description
    desc = definition.findtext("./{*}description", default="").strip()

    if code:
        rows.append((code, desc))

# 取得件数の確認（デバッグ用：0ならXPathが違う）
print("rows:", len(rows))

# CSV出力（Excel対策でBOM付きUTF-8）
with open("Common_dmCode.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["code", "description"])
    w.writerows(rows)
