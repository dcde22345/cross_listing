import pandas as pd
import os

from flask import Flask, jsonify, request
from flask_cors import CORS
from IPython import display

app = Flask(__name__)
CORS(app)  # 啟用跨域資源共享

UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)  # 確保上傳資料夾存在
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/upload', methods=['POST'])
def upload_files_and_compare():
    try:
        # ----------------------upload part---------------------------
        # 檢查是否有檔案上傳
        if 'file1' not in request.files or 'file2' not in request.files:
            return jsonify({'error': '需要同時上傳兩個檔案'}), 400

        file1 = request.files['file1']
        file2 = request.files['file2']

        # 檢查檔案格式
        if not file1.filename.endswith(('.xlsx', '.xls')) or not file2.filename.endswith(('.xlsx', '.xls')):
            return jsonify({'error': '僅支援 Excel 檔案'}), 400

        # 儲存上傳的檔案
        file1_path = os.path.join(app.config['UPLOAD_FOLDER'], file1.filename)
        file2_path = os.path.join(app.config['UPLOAD_FOLDER'], file2.filename)
        file1.save(file1_path)
        file2.save(file2_path)

        # ----------------------compare part---------------------------

        # 使用 pandas 讀取 Excel 檔案
        df1 = pd.read_excel(file1_path)
        df2 = pd.read_excel(file2_path)

        name1_list = list(df1['姓名'].dropna())
        name2_list = list(df2['姓名'].dropna())


        # 重榜姓名
        same_name_list = []

        # 比對邏輯
        for name1 in name1_list:
            # 刪除 name1 前後的空白字元，並去掉 name1 中間的空白字元
            name1 = name1.strip().replace(" ", "")

            for name2 in name2_list:
                # 刪除 name2 前後的空白字元，並去掉 name2 中間的空白字元
                name2 = name2.strip().replace(" ", "")

                # 兩個字的名字
                if len(name2) == 2 and len(name1) == 2:
                    # 比對第一個字就好
                    if name1[0] == name2[0]:
                        same_name_list.append(name1)
                else:
                    # 比對最後一個字
                    if name1[-1] == name2[-1] and name1[0] == name2[0]:
                        same_name_list.append(name1)
                        break

        # 刪除上傳的檔案
        os.remove(file1_path)
        os.remove(file2_path)

        if(len(same_name_list) == 0):
            return {'message': '對比完成', 'result':['沒有相同的人']}, 200
        return jsonify({'message': '對比完成', 'result': same_name_list}), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=3001, debug=True)
