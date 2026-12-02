import { useState } from "react";
import api from "./api/api";
import { PlusCircle, CheckCircle, AlertCircle } from "lucide-react";

export default function TransactionPage({ onSuccess }) {
  const [form, setForm] = useState({
    customer_id: "",
    transaction_time: new Date(
      Date.now() - new Date().getTimezoneOffset() * 60000
    ).toISOString().slice(0, 16),
    transaction_type: "Debit",
    category: "Shopping",
    amount: "",
    payment_method: "UPI",
    merchant: "",
    city: "",
    device_type: "Mobile",
    status: "Success",
  });

  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setMessage("");
    setError("");

    try {
      await api.post("/transactions", {
        ...form,
        amount: Number(form.amount),
        transaction_time: new Date(form.transaction_time).toISOString(),
      });

      setMessage("Transaction added successfully!");

      if (onSuccess) {
        await onSuccess();
      }

      setForm({
        customer_id: "",
        transaction_time: new Date(
          Date.now() - new Date().getTimezoneOffset() * 60000
        ).toISOString().slice(0, 16),
        transaction_type: "Debit",
        category: "Shopping",
        amount: "",
        payment_method: "UPI",
        merchant: "",
        city: "",
        device_type: "Mobile",
        status: "Success",
      });
    } catch (err) {
      setError(
        err.response?.data?.detail || "Unable to add transaction."
      );
    } finally {
      setLoading(false);
    }
  };

  const inputClass =
    "w-full rounded-lg border border-slate-700 bg-slate-900 px-4 py-3 text-white outline-none focus:border-blue-500";

  const fields = [
    { name: "customer_id", label: "Customer ID", type: "text" },
    { name: "transaction_time", label: "Transaction Date", type: "datetime-local" },
    { name: "amount", label: "Amount (₹)", type: "number" },
    { name: "merchant", label: "Merchant", type: "text" },
    { name: "city", label: "City", type: "text" },
  ];

  const selects = [
    {
      name: "transaction_type",
      label: "Transaction Type",
      options: ["Debit", "Credit"],
    },
    {
      name: "category",
      label: "Category",
      options: [
        "Shopping",
        "Food",
        "Travel",
        "Bills",
        "Entertainment",
        "Healthcare",
        "Other",
      ],
    },
    {
      name: "payment_method",
      label: "Payment Method",
      options: [
        "UPI",
        "Credit Card",
        "Debit Card",
        "Net Banking",
        "Cash",
        "Wallet",
      ],
    },
    {
      name: "device_type",
      label: "Device",
      options: ["Mobile", "Desktop", "Tablet", "POS", "Other"],
    },
    {
      name: "status",
      label: "Status",
      options: ["Success", "Failed"],
    },
  ];

  return (
    <div className="space-y-6 text-white">
      <div>
        <h1 className="text-2xl font-bold">Add Transaction</h1>
        <p className="mt-2 text-slate-400">
          Enter financial transaction details.
        </p>
      </div>

      <form
        onSubmit={handleSubmit}
        className="grid grid-cols-1 gap-5 rounded-2xl border border-slate-800 bg-slate-950 p-6 md:grid-cols-2"
      >
        {fields.map((field) => (
          <div key={field.name}>
            <label className="mb-2 block text-sm text-slate-300">
              {field.label}
            </label>

            <input
              className={inputClass}
              type={field.type}
              name={field.name}
              value={form[field.name]}
              onChange={handleChange}
              min={field.name === "amount" ? "0.01" : undefined}
              step={field.name === "amount" ? "0.01" : undefined}
              required
            />
          </div>
        ))}

        {selects.map((field) => (
          <div key={field.name}>
            <label className="mb-2 block text-sm text-slate-300">
              {field.label}
            </label>

            <select
              className={inputClass}
              name={field.name}
              value={form[field.name]}
              onChange={handleChange}
            >
              {field.options.map((option) => (
                <option key={option} value={option}>
                  {option}
                </option>
              ))}
            </select>
          </div>
        ))}

        {message && (
          <div className="flex items-center gap-2 rounded-lg bg-green-900/30 p-3 text-green-400 md:col-span-2">
            <CheckCircle size={18} />
            {message}
          </div>
        )}

        {error && (
          <div className="flex items-center gap-2 rounded-lg bg-red-900/30 p-3 text-red-400 md:col-span-2">
            <AlertCircle size={18} />
            {error}
          </div>
        )}

        <button
          type="submit"
          disabled={loading}
          className="flex items-center justify-center gap-2 rounded-lg bg-blue-600 px-5 py-3 font-semibold hover:bg-blue-700 disabled:opacity-50 md:col-span-2"
        >
          <PlusCircle size={19} />
          {loading ? "Saving..." : "Add Transaction"}
        </button>
      </form>
    </div>
  );
}
