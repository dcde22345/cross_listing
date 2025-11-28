import React, { useState } from "react";
import axios from "axios";
import "bootstrap/dist/css/bootstrap.min.css";
import { Container, Form, Button, Alert, Table } from "react-bootstrap";

function App() {
  const [file1, setFile1] = useState(null);
  const [file2, setFile2] = useState(null);
  const [result, setResult] = useState([]);
  const [error, setError] = useState("");

  const handleFileChange1 = (e) => setFile1(e.target.files[0]);
  const handleFileChange2 = (e) => setFile2(e.target.files[0]);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setResult([]);

    if (!file1 || !file2) {
      setError("請選擇兩個檔案上傳！");
      return;
    }

    const formData = new FormData();
    formData.append("file1", file1);
    formData.append("file2", file2);

    try {
      const response = await axios.post("http://127.0.0.1:3001/upload", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });
      setResult(response.data.result);
    } catch (err) {
      setError(err.response?.data?.error || "上傳過程中發生錯誤！");
    }
  };

  return (
    <Container className="mt-5">
      <h1 className="text-center">交叉榜單比對工具</h1>
      <Form onSubmit={handleSubmit} className="mt-4">
        <Form.Group controlId="formFile1" className="mb-3">
          <Form.Label>上傳本校Excel名單</Form.Label>
          <Form.Control type="file" onChange={handleFileChange1} />
        </Form.Group>
        <Form.Group controlId="formFile2" className="mb-3">
          <Form.Label>上傳外校Excel名單</Form.Label>
          <Form.Control type="file" onChange={handleFileChange2} />
        </Form.Group>
        <Button variant="primary" type="submit">
          開始比對
        </Button>
      </Form>

      {error && (
        <Alert variant="danger" className="mt-4">
          {error}
        </Alert>
      )}

      {result.length > 0 && (
        <div className="mt-4">
          <h3>比對結果</h3>
          <Table striped bordered hover>
            <thead>
              <tr>
                <th>#</th>
                <th>姓名</th>
              </tr>
            </thead>
            <tbody>
              {result.map((name, index) => (
                <tr key={index}>
                  <td>{index + 1}</td>
                  <td>{name}</td>
                </tr>
              ))}
            </tbody>
          </Table>
        </div>
      )}
    </Container>
  );
}

export default App;
