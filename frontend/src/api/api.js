import axios from "axios";

const api = axios.create({
  baseURL: "https://finsight-ai-z5dp.onrender.com",
  headers: {
    "Content-Type": "application/json",
  },
});

export default api;