
import { useState, useEffect } from "react";
import api from "./api/api";
import TransactionPage from "./TransactionPage.jsx";

import {
  LayoutDashboard,
  ShieldAlert,
  CreditCard,
  ChartNoAxesCombined,
  Bot,
  Bell,
  Menu,
  Wallet,
  Activity,
  Users,
  ArrowUpRight,
  Send,
  RefreshCw,
  TrendingUp,
  Store,
  AlertTriangle,
  XCircle,
  PlusCircle,
} from "lucide-react";

import {
  ResponsiveContainer,
  AreaChart,
  Area,
  BarChart,
  Bar,
  PieChart,
  Pie,
  Cell,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
} from "recharts";

import toast, { Toaster } from "react-hot-toast";

/* =========================================================
   CONSTANTS
========================================================= */

const navigation = [
  { name: "Dashboard", icon: LayoutDashboard },
  { name: "Add Transaction", icon: PlusCircle },
  { name: "Fraud Detection", icon: ShieldAlert },
  { name: "Credit Risk", icon: CreditCard },
  { name: "Analytics", icon: ChartNoAxesCombined },
  { name: "AI Analyst", icon: Bot },
];

const COLORS = [
  "#06b6d4",
  "#8b5cf6",
  "#10b981",
  "#f59e0b",
  "#f43f5e",
  "#3b82f6",
  "#a855f7",
  "#14b8a6",
];

const formatNumber = (value) =>
  Number(value || 0).toLocaleString("en-IN");

const formatCurrency = (value) =>
  `₹${Number(value || 0).toLocaleString("en-IN", {
    maximumFractionDigits: 2,
  })}`;

const formatPercentage = (value) =>
  `${Number(value || 0).toFixed(2)}%`;

/* =========================================================
   MAIN APP
========================================================= */

function App() {
  const [activePage, setActivePage] = useState("Dashboard");
  const [mobileMenu, setMobileMenu] = useState(false);

  const [analytics, setAnalytics] = useState(null);
  const [monthlyData, setMonthlyData] = useState([]);
  const [categoryData, setCategoryData] = useState([]);
  const [statusData, setStatusData] = useState([]);
  const [debitCreditData, setDebitCreditData] = useState([]);

  const [cityData, setCityData] = useState([]);
  const [customerData, setCustomerData] = useState([]);
  const [merchantData, setMerchantData] = useState([]);
  const [deviceData, setDeviceData] = useState([]);
  const [failedData, setFailedData] = useState([]);
  const [highValueData, setHighValueData] = useState([]);

  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  /* =========================================================
     FETCH DASHBOARD AND ANALYTICS DATA
  ========================================================= */

  const fetchDashboardData = async () => {
    setLoading(true);
    setError("");

    try {
      const endpoints = [
        "/api/v1/analytics/summary",
        "/api/v1/analytics/monthly",
        "/api/v1/analytics/categories",
        "/api/v1/analytics/status",
        "/api/v1/analytics/debit-credit",
        "/api/v1/analytics/cities",
        "/api/v1/analytics/top-customers",
        "/api/v1/analytics/top-merchants",
        "/api/v1/analytics/devices",
        "/api/v1/analytics/failed-transactions",
        "/api/v1/analytics/high-value-transactions",
      ];

      const responses = await Promise.all(
        endpoints.map((endpoint) => api.get(endpoint))
      );

      setAnalytics(responses[0].data);

      setMonthlyData(
        responses[1].data.map((item) => ({
          ...item,
          month_name: new Date(
            item.year,
            item.month - 1
          ).toLocaleString("en-IN", {
            month: "short",
            year: "2-digit",
          }),
        }))
      );

      setCategoryData(responses[2].data);
      setStatusData(responses[3].data);
      setDebitCreditData(responses[4].data);
      setCityData(responses[5].data);
      setCustomerData(responses[6].data);
      setMerchantData(responses[7].data);
      setDeviceData(responses[8].data);
      setFailedData(responses[9].data);
      setHighValueData(responses[10].data);

    } catch (err) {
      console.error("Dashboard API Error:", err);

      setError(
        "Unable to load analytics. Please check whether the backend is running."
      );

    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchDashboardData();
  }, []);

  /* =========================================================
     NAVIGATION
  ========================================================= */

  const changePage = (page) => {
    setActivePage(page);
    setMobileMenu(false);
  };

  /* =========================================================
     MAIN LAYOUT
  ========================================================= */

  return (
    <div className="min-h-screen bg-slate-950 text-white flex">

      <Toaster position="top-right" />

      {/* SIDEBAR */}

      <aside
        className={`fixed md:static z-40 inset-y-0 left-0 w-64 bg-slate-900 border-r border-slate-800 p-5 flex flex-col transition-transform ${
          mobileMenu
            ? "translate-x-0"
            : "-translate-x-full md:translate-x-0"
        }`}
      >

        <h1 className="text-2xl font-bold text-cyan-400 mb-10">
          FinSight AI
        </h1>

        <p className="text-xs text-slate-500 uppercase mb-4">
          Main Menu
        </p>

        <nav className="space-y-2">

          {navigation.map((item) => {
            const Icon = item.icon;

            return (
              <button
                key={item.name}
                onClick={() => changePage(item.name)}
                className={`w-full flex items-center gap-3 px-4 py-3 rounded-xl text-sm transition ${
                  activePage === item.name
                    ? "bg-cyan-500/10 text-cyan-400"
                    : "text-slate-400 hover:bg-slate-800 hover:text-white"
                }`}
              >
                <Icon size={19} />
                {item.name}
              </button>
            );
          })}

        </nav>

        <div className="mt-auto">

          <div className="mt-5 p-4 bg-slate-800 rounded-xl">

            <p className="text-sm font-semibold">
              FinSight AI
            </p>

            <p className="text-xs text-slate-400 mt-1">
              Financial Intelligence Platform
            </p>

          </div>

        </div>

      </aside>

      {/* MOBILE OVERLAY */}

      {mobileMenu && (
        <div
          onClick={() => setMobileMenu(false)}
          className="fixed inset-0 bg-black/60 z-30 md:hidden"
        />
      )}

      {/* MAIN CONTENT */}

      <main className="flex-1 min-w-0">

        {/* TOPBAR */}

        <header className="h-20 border-b border-slate-800 flex items-center justify-between px-5 md:px-8">

          <div className="flex items-center gap-3">

            <button
              onClick={() => setMobileMenu(!mobileMenu)}
              className="md:hidden"
            >
              <Menu className="text-slate-400" />
            </button>

            <div>

              <h2 className="text-xl font-semibold">
                {activePage}
              </h2>

              <p className="text-xs text-slate-400">
                Financial Intelligence Overview
              </p>

            </div>

          </div>

          <div className="flex items-center gap-5">

            <button
              onClick={fetchDashboardData}
              title="Refresh analytics"
              className="text-slate-400 hover:text-cyan-400"
            >
              <RefreshCw size={19} />
            </button>

            <Bell className="text-slate-400" />

            <div className="w-9 h-9 rounded-full bg-cyan-500 flex items-center justify-center font-bold text-slate-950">
              F
            </div>

          </div>

        </header>

        {/* PAGE CONTENT */}

        <section className="p-5 md:p-8">

          {error && (
            <div className="bg-red-500/10 border border-red-500/30 text-red-400 p-4 rounded-xl mb-6">
              {error}
            </div>
          )}

          {/* DASHBOARD */}

          {activePage === "Dashboard" && (
            <DashboardPage
              analytics={analytics}
              monthlyData={monthlyData}
              categoryData={categoryData}
              statusData={statusData}
              debitCreditData={debitCreditData}
              loading={loading}
              setActivePage={changePage}
            />
          )}

          {/* ADD TRANSACTION */}

          {activePage === "Add Transaction" && (
            <TransactionPage
              onSuccess={fetchDashboardData}
            />
          )}

          {/* ANALYTICS */}

          {activePage === "Analytics" && (
            <AnalyticsPage
              cityData={cityData}
              customerData={customerData}
              merchantData={merchantData}
              deviceData={deviceData}
              failedData={failedData}
              highValueData={highValueData}
              loading={loading}
            />
          )}

          {/* FRAUD DETECTION */}

          {activePage === "Fraud Detection" && (
            <FraudDetectionPage />
          )}

          {/* CREDIT RISK */}

          {activePage === "Credit Risk" && (
            <CreditRiskPage />
          )}

          {/* AI ANALYST */}

          {activePage === "AI Analyst" && (
            <AIAnalystPage />
          )}

        </section>

      </main>

    </div>
  );
}

/* =========================================================
   DASHBOARD
========================================================= */

function DashboardPage({
  analytics,
  monthlyData,
  categoryData,
  statusData,
  debitCreditData,
  loading,
  setActivePage,
}) {
  return (
    <div>

      <div className="flex flex-wrap justify-between items-center gap-3 mb-8">

        <div>

          <h1 className="text-2xl font-bold">
            Welcome to FinSight AI
          </h1>

          <p className="text-slate-400 text-sm mt-1">
            Monitor financial transactions and risk intelligence.
          </p>

        </div>

        <span className="text-xs bg-green-500/10 text-green-400 px-4 py-2 rounded-full">
          ● System Dashboard
        </span>

      </div>

      {/* KPI CARDS */}

      <div className="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-5">

        <KpiCard
          title="Total Transactions"
          value={
            loading
              ? "Loading..."
              : formatNumber(analytics?.total_transactions)
          }
          subtitle="Total recorded transactions"
          icon={Wallet}
        />

        <KpiCard
          title="Total Transaction Amount"
          value={
            loading
              ? "Loading..."
              : formatCurrency(analytics?.total_amount)
          }
          subtitle="Total transaction value"
          icon={CreditCard}
        />

        <KpiCard
          title="Average Transaction"
          value={
            loading
              ? "Loading..."
              : formatCurrency(analytics?.average_transaction)
          }
          subtitle="Average transaction value"
          icon={Activity}
        />

        <KpiCard
          title="Failed Transactions"
          value={
            loading
              ? "Loading..."
              : formatNumber(analytics?.failed_transactions)
          }
          subtitle="Failed transaction count"
          icon={AlertTriangle}
        />

      </div>

      {/* MONTHLY TRANSACTIONS */}

      <div className="mt-8">

        <ChartCard title="Monthly Transaction Analytics">

          <ResponsiveContainer width="100%" height="100%">

            <AreaChart data={monthlyData}>

              <defs>

                <linearGradient
                  id="monthlyGradient"
                  x1="0"
                  y1="0"
                  x2="0"
                  y2="1"
                >

                  <stop
                    offset="5%"
                    stopColor="#06b6d4"
                    stopOpacity={0.4}
                  />

                  <stop
                    offset="95%"
                    stopColor="#06b6d4"
                    stopOpacity={0}
                  />

                </linearGradient>

              </defs>

              <CartesianGrid
                strokeDasharray="3 3"
                stroke="#334155"
              />

              <XAxis
                dataKey="month_name"
                stroke="#94a3b8"
              />

              <YAxis stroke="#94a3b8" />

              <Tooltip content={<CustomTooltip />} />

              <Area
                type="monotone"
                dataKey="transaction_count"
                name="Transactions"
                stroke="#06b6d4"
                strokeWidth={3}
                fill="url(#monthlyGradient)"
              />

            </AreaChart>

          </ResponsiveContainer>

        </ChartCard>

      </div>

      {/* CATEGORY AND STATUS */}

      <div className="grid grid-cols-1 xl:grid-cols-2 gap-5 mt-8">

        <ChartCard title="Category-wise Transactions">

          <ResponsiveContainer width="100%" height="100%">

            <PieChart>

              <Pie
                data={categoryData}
                dataKey="transaction_count"
                nameKey="category"
                cx="50%"
                cy="50%"
                outerRadius={105}
                label
              >

                {categoryData.map((item, index) => (
                  <Cell
                    key={item.category}
                    fill={COLORS[index % COLORS.length]}
                  />
                ))}

              </Pie>

              <Tooltip content={<CustomTooltip />} />
              <Legend />

            </PieChart>

          </ResponsiveContainer>

        </ChartCard>

        <ChartCard title="Transaction Status">

          <ResponsiveContainer width="100%" height="100%">

            <BarChart data={statusData}>

              <CartesianGrid
                strokeDasharray="3 3"
                stroke="#334155"
              />

              <XAxis
                dataKey="status"
                stroke="#94a3b8"
              />

              <YAxis stroke="#94a3b8" />

              <Tooltip content={<CustomTooltip />} />

              <Bar
                dataKey="transaction_count"
                name="Transactions"
                fill="#06b6d4"
                radius={[6, 6, 0, 0]}
              />

            </BarChart>

          </ResponsiveContainer>

        </ChartCard>

      </div>

      {/* DEBIT CREDIT */}

      <div className="mt-8">

        <ChartCard title="Debit vs Credit Analysis">

          <ResponsiveContainer width="100%" height="100%">

            <BarChart data={debitCreditData}>

              <CartesianGrid
                strokeDasharray="3 3"
                stroke="#334155"
              />

              <XAxis
                dataKey="transaction_type"
                stroke="#94a3b8"
              />

              <YAxis stroke="#94a3b8" />

              <Tooltip content={<CustomTooltip />} />
              <Legend />

              <Bar
                dataKey="transaction_count"
                name="Transaction Count"
                fill="#06b6d4"
                radius={[6, 6, 0, 0]}
              />

              <Bar
                dataKey="total_amount"
                name="Total Amount"
                fill="#8b5cf6"
                radius={[6, 6, 0, 0]}
              />

            </BarChart>

          </ResponsiveContainer>

        </ChartCard>

      </div>

      {/* AI ANALYST */}

      <div className="bg-slate-900 border border-slate-800 rounded-2xl p-6 mt-8">

        <div className="flex justify-between items-center mb-6">

          <h3 className="font-semibold">
            AI Financial Analyst
          </h3>

          <Bot className="text-cyan-400" />

        </div>

        <div className="flex flex-col items-center justify-center text-center py-8">

          <div className="w-16 h-16 bg-cyan-500/10 rounded-full flex items-center justify-center mb-4">

            <Bot size={32} className="text-cyan-400" />

          </div>

          <h4 className="font-semibold mb-2">
            Your AI Financial Assistant
          </h4>

          <p className="text-sm text-slate-400 max-w-md">
            Ask questions about transactions, fraud detection,
            customers and financial performance.
          </p>

          <button
            onClick={() => setActivePage("AI Analyst")}
            className="mt-5 bg-cyan-500 hover:bg-cyan-400 text-slate-950 font-semibold px-5 py-2 rounded-lg text-sm"
          >
            Open AI Analyst
            <ArrowUpRight size={15} className="inline ml-2" />
          </button>

        </div>

      </div>

    </div>
  );
}

/* =========================================================
   ANALYTICS PAGE
========================================================= */

function AnalyticsPage({
  cityData,
  customerData,
  merchantData,
  deviceData,
  failedData,
  highValueData,
  loading,
}) {
  return (
    <div>

      <PageHeading
        title="Financial Analytics"
        description="Explore transaction patterns and financial performance."
      />

      {loading ? (
        <Loading />
      ) : (
        <>

          <div className="grid grid-cols-1 xl:grid-cols-2 gap-5">

            <ChartCard title="Top Cities by Transaction Volume">

              <ResponsiveContainer width="100%" height="100%">

                <BarChart data={cityData.slice(0, 10)} layout="vertical">

                  <CartesianGrid
                    strokeDasharray="3 3"
                    stroke="#334155"
                  />

                  <XAxis type="number" stroke="#94a3b8" />

                  <YAxis
                    type="category"
                    dataKey="city"
                    stroke="#94a3b8"
                    width={100}
                  />

                  <Tooltip content={<CustomTooltip />} />

                  <Bar
                    dataKey="transaction_count"
                    name="Transactions"
                    fill="#06b6d4"
                    radius={[0, 6, 6, 0]}
                  />

                </BarChart>

              </ResponsiveContainer>

            </ChartCard>

            <ChartCard title="Device Analytics">

              <ResponsiveContainer width="100%" height="100%">

                <PieChart>

                  <Pie
                    data={deviceData}
                    dataKey="transaction_count"
                    nameKey="device_type"
                    cx="50%"
                    cy="50%"
                    outerRadius={100}
                    label
                  >

                    {deviceData.map((item, index) => (
                      <Cell
                        key={item.device_type}
                        fill={COLORS[index % COLORS.length]}
                      />
                    ))}

                  </Pie>

                  <Tooltip content={<CustomTooltip />} />
                  <Legend />

                </PieChart>

              </ResponsiveContainer>

            </ChartCard>

          </div>

          <div className="grid grid-cols-1 xl:grid-cols-2 gap-5 mt-8">

            <DataTable
              title="Top Customers"
              icon={Users}
              columns={[
                ["customer_id", "Customer"],
                ["transaction_count", "Transactions"],
                ["total_amount", "Total Amount"],
              ]}
              data={customerData}
              currencyColumns={["total_amount"]}
            />

            <DataTable
              title="Top Merchants"
              icon={Store}
              columns={[
                ["merchant", "Merchant"],
                ["transaction_count", "Transactions"],
                ["total_amount", "Total Amount"],
              ]}
              data={merchantData}
              currencyColumns={["total_amount"]}
            />

          </div>

          <div className="grid grid-cols-1 xl:grid-cols-2 gap-5 mt-8">

            <DataTable
              title="Failed Transactions"
              icon={XCircle}
              columns={[
                ["customer_id", "Customer"],
                ["merchant", "Merchant"],
                ["amount", "Amount"],
                ["status", "Status"],
              ]}
              data={failedData.slice(0, 10)}
              currencyColumns={["amount"]}
            />

            <DataTable
              title="High Value Transactions"
              icon={TrendingUp}
              columns={[
                ["customer_id", "Customer"],
                ["merchant", "Merchant"],
                ["amount", "Amount"],
                ["status", "Status"],
              ]}
              data={highValueData.slice(0, 10)}
              currencyColumns={["amount"]}
            />

          </div>

        </>
      )}

    </div>
  );
}

/* =========================================================
   FRAUD DETECTION PAGE
========================================================= */

function FraudDetectionPage() {
  const initialValues = {
    Time: 0,
    Amount: 1000,
    ...Object.fromEntries(
      Array.from({ length: 28 }, (_, index) => [
        `V${index + 1}`,
        0,
      ])
    ),
  };

  const [formData, setFormData] = useState(initialValues);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => {
    const { name, value } = e.target;

    setFormData((previous) => ({
      ...previous,
      [name]: value === "" ? "" : Number(value),
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    setLoading(true);
    setResult(null);

    try {
      const response = await api.post(
        "/api/v1/fraud/predict",
        formData
      );

      setResult(response.data);

      toast.success("Fraud prediction completed!");

    } catch (err) {
      console.error("Fraud Prediction Error:", err);

      toast.error(
        err.response?.data?.detail ||
        "Fraud prediction failed."
      );

    } finally {
      setLoading(false);
    }
  };

  return (
    <div>

      <PageHeading
        title="Fraud Detection"
        description="Analyze transactions using your trained machine learning model and SHAP explainability."
      />

      <div className="bg-slate-900 border border-slate-800 rounded-2xl p-6 mb-6">

        <div className="flex items-center gap-3 mb-3">

          <ShieldAlert className="text-cyan-400" size={25} />

          <h3 className="font-semibold text-lg">
            Fraud Detection Model
          </h3>

        </div>

        <p className="text-sm text-slate-400">
          Enter the transaction Time, Amount and PCA features.
          The model will calculate the probability of fraud.
        </p>

        <p className="text-xs text-amber-400 mt-3">
          Note: These fields use the same feature format as the
          original credit card fraud dataset. Use properly prepared
          feature values for meaningful predictions.
        </p>

      </div>

      <form onSubmit={handleSubmit}>

        <div className="bg-slate-900 border border-slate-800 rounded-2xl p-6">

          <h3 className="font-semibold mb-5">
            Transaction Information
          </h3>

          <div className="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-3 gap-4">

            <InputField
              label="Time"
              name="Time"
              value={formData.Time}
              onChange={handleChange}
            />

            <InputField
              label="Amount"
              name="Amount"
              value={formData.Amount}
              onChange={handleChange}
            />

          </div>

          <h3 className="font-semibold mt-8 mb-5">
            PCA Features
          </h3>

          <div className="grid grid-cols-2 sm:grid-cols-3 xl:grid-cols-4 gap-4">

            {Array.from({ length: 28 }, (_, index) => {
              const name = `V${index + 1}`;

              return (
                <InputField
                  key={name}
                  label={name}
                  name={name}
                  value={formData[name]}
                  onChange={handleChange}
                />
              );
            })}

          </div>

          <button
            type="submit"
            disabled={loading}
            className="mt-8 w-full sm:w-auto bg-cyan-500 hover:bg-cyan-400 disabled:opacity-50 text-slate-950 font-semibold px-7 py-3 rounded-xl"
          >
            {loading ? "Analyzing..." : "Detect Fraud"}
          </button>

        </div>

      </form>

      {result && (
        <>

          <div className="bg-slate-900 border border-slate-800 rounded-2xl p-6 mt-8">

            <h3 className="text-lg font-semibold mb-6">
              Fraud Detection Results
            </h3>

            <div className="grid grid-cols-1 sm:grid-cols-3 gap-5">

              <ResultCard
                title="Prediction"
                value={result.prediction}
                color={
                  result.prediction === "FRAUDULENT"
                    ? "text-red-400"
                    : "text-green-400"
                }
              />

              <ResultCard
                title="Fraud Probability"
                value={formatPercentage(
                  result.fraud_probability * 100
                )}
                color="text-cyan-400"
              />

              <ResultCard
                title="Risk Level"
                value={result.risk_level}
                color={
                  result.risk_level === "HIGH"
                    ? "text-red-400"
                    : "text-green-400"
                }
              />

            </div>

            <div className="mt-6 p-4 bg-slate-800 rounded-xl">

              <p className="text-sm text-slate-300">
                {result.message}
              </p>

              <p className="text-xs text-slate-500 mt-2">
                Model threshold: {result.threshold}
              </p>

            </div>

          </div>

          <SHAPExplanation
            explanation={result.explanation}
          />

        </>
      )}

    </div>
  );
}

/* =========================================================
   SHAP EXPLAINABILITY
========================================================= */

function SHAPExplanation({ explanation }) {
  if (!explanation || !explanation.available) {
    return (
      <div className="bg-slate-900 border border-amber-500/30 rounded-2xl p-6 mt-8">

        <div className="flex items-center gap-3">

          <AlertTriangle className="text-amber-400" />

          <h3 className="font-semibold">
            SHAP Explanation Unavailable
          </h3>

        </div>

        <p className="text-sm text-slate-400 mt-3">
          {explanation?.message ||
            "The prediction was completed, but the backend did not return SHAP explanation data."}
        </p>

      </div>
    );
  }

  const rawFeatures =
    explanation.top_features ||
    explanation.all_features ||
    [];

  const features = rawFeatures
    .map((item) => ({
      feature:
        item.feature ??
        item.feature_name ??
        item.name ??
        "Unknown",

      value:
        item.value ??
        item.input_value ??
        0,

      shapValue: Number(
        item.shap_value ??
        item.shap ??
        item.contribution ??
        0
      ),
    }))
    .sort(
      (a, b) =>
        Math.abs(b.shapValue) - Math.abs(a.shapValue)
    );

  const chartData = features.slice(0, 8).map((item) => ({
    ...item,
    fill:
      item.shapValue >= 0
        ? "#f43f5e"
        : "#10b981",
  }));

  const positiveCount = features.filter(
    (item) => item.shapValue > 0
  ).length;

  const negativeCount = features.filter(
    (item) => item.shapValue < 0
  ).length;

  return (
    <div className="bg-slate-900 border border-slate-800 rounded-2xl p-6 mt-8">

      <div className="flex flex-wrap justify-between items-center gap-3 mb-6">

        <div>

          <h3 className="text-xl font-bold">
            SHAP Explainability
          </h3>

          <p className="text-sm text-slate-400 mt-1">
            Understanding why the model predicted this transaction.
          </p>

        </div>

        <div className="px-4 py-2 rounded-full bg-purple-500/10 text-purple-400 text-xs font-semibold">
          Model Explainability
        </div>

      </div>

      <div className="grid grid-cols-1 sm:grid-cols-2 gap-5 mb-8">

        <div className="bg-slate-800 rounded-xl p-5">

          <p className="text-sm text-slate-400">
            Features Pushing Towards Fraud
          </p>

          <h2 className="text-3xl font-bold text-red-400 mt-3">
            {positiveCount}
          </h2>

          <p className="text-xs text-slate-500 mt-2">
            Positive SHAP contributions
          </p>

        </div>

        <div className="bg-slate-800 rounded-xl p-5">

          <p className="text-sm text-slate-400">
            Features Pushing Away From Fraud
          </p>

          <h2 className="text-3xl font-bold text-green-400 mt-3">
            {negativeCount}
          </h2>

          <p className="text-xs text-slate-500 mt-2">
            Negative SHAP contributions
          </p>

        </div>

      </div>

      <div className="bg-slate-800 rounded-xl p-5 mb-8">

        <h4 className="font-semibold mb-2">
          Top Feature Contributions
        </h4>

        <p className="text-xs text-slate-400 mb-6">
          Features with the largest absolute SHAP values.
        </p>

        {chartData.length > 0 ? (

          <div className="h-[380px] w-full">

            <ResponsiveContainer width="100%" height="100%">

              <BarChart
                data={chartData}
                layout="vertical"
                margin={{
                  top: 5,
                  right: 25,
                  left: 20,
                  bottom: 5,
                }}
              >

                <CartesianGrid
                  strokeDasharray="3 3"
                  stroke="#334155"
                />

                <XAxis
                  type="number"
                  stroke="#94a3b8"
                />

                <YAxis
                  type="category"
                  dataKey="feature"
                  stroke="#94a3b8"
                  width={65}
                />

                <Tooltip
                  formatter={(value) => [
                    Number(value).toFixed(6),
                    "SHAP Value",
                  ]}
                  contentStyle={{
                    backgroundColor: "#020617",
                    border: "1px solid #334155",
                    borderRadius: "10px",
                  }}
                />

                <Bar
                  dataKey="shapValue"
                  name="SHAP Contribution"
                  radius={[0, 5, 5, 0]}
                >

                  {chartData.map((item, index) => (
                    <Cell
                      key={index}
                      fill={item.fill}
                    />
                  ))}

                </Bar>

              </BarChart>

            </ResponsiveContainer>

          </div>

        ) : (
          <p className="text-sm text-slate-400 text-center py-10">
            No feature contribution data available.
          </p>
        )}

        <div className="flex flex-wrap gap-6 mt-5 text-xs">

          <div className="flex items-center gap-2">

            <span className="w-3 h-3 rounded-sm bg-rose-500" />

            <span className="text-slate-300">
              Pushes towards fraud
            </span>

          </div>

          <div className="flex items-center gap-2">

            <span className="w-3 h-3 rounded-sm bg-emerald-500" />

            <span className="text-slate-300">
              Pushes away from fraud
            </span>

          </div>

        </div>

      </div>

      <div className="bg-slate-800 rounded-xl p-5">

        <h4 className="font-semibold mb-5">
          Feature Contribution Details
        </h4>

        <div className="overflow-x-auto">

          <table className="w-full text-sm text-left">

            <thead>

              <tr className="text-slate-400 border-b border-slate-700">

                <th className="py-3 px-3">
                  Feature
                </th>

                <th className="py-3 px-3">
                  Input Value
                </th>

                <th className="py-3 px-3">
                  SHAP Value
                </th>

                <th className="py-3 px-3">
                  Influence
                </th>

              </tr>

            </thead>

            <tbody>

              {features.length === 0 ? (

                <tr>

                  <td
                    colSpan={4}
                    className="text-center py-8 text-slate-500"
                  >
                    No feature details available.
                  </td>

                </tr>

              ) : (

                features.map((item, index) => (

                  <tr
                    key={`${item.feature}-${index}`}
                    className="border-b border-slate-700/70"
                  >

                    <td className="py-3 px-3 font-medium text-slate-200">
                      {item.feature}
                    </td>

                    <td className="py-3 px-3 text-slate-300">
                      {Number(item.value).toFixed(4)}
                    </td>

                    <td className="py-3 px-3 text-slate-300">
                      {item.shapValue.toFixed(6)}
                    </td>

                    <td
                      className={`py-3 px-3 font-semibold ${
                        item.shapValue > 0
                          ? "text-red-400"
                          : item.shapValue < 0
                          ? "text-green-400"
                          : "text-slate-400"
                      }`}
                    >
                      {item.shapValue > 0
                        ? "Towards Fraud"
                        : item.shapValue < 0
                        ? "Away From Fraud"
                        : "Neutral"}
                    </td>

                  </tr>

                ))

              )}

            </tbody>

          </table>

        </div>

      </div>

      <div className="mt-6 p-5 bg-cyan-500/5 border border-cyan-500/20 rounded-xl">

        <h4 className="font-semibold text-cyan-400 mb-2">
          How to Interpret SHAP Values
        </h4>

        <p className="text-sm text-slate-300 leading-relaxed">
          SHAP explains how individual features contribute to
          the model output. A positive SHAP value pushes the
          model output towards the fraud class, while a negative
          SHAP value pushes it away from the fraud class.
          Larger absolute values indicate stronger contributions.
        </p>

        <p className="text-xs text-slate-500 mt-3">
          Important: SHAP values are feature contributions,
          not fraud probabilities or proof of causation.
        </p>

        {explanation.explanation && (
          <p className="text-sm text-slate-300 mt-4">
            {explanation.explanation}
          </p>
        )}

      </div>

    </div>
  );
}

/* =========================================================
   CREDIT RISK PAGE
========================================================= */

function CreditRiskPage() {
  const initialValues = {
    person_age: 25,
    person_income: 50000,
    person_home_ownership: "RENT",
    person_emp_length: 2,
    loan_intent: "PERSONAL",
    loan_grade: "A",
    loan_amnt: 10000,
    loan_int_rate: 10,
    loan_percent_income: 0.2,
    cb_person_default_on_file: "N",
    cb_person_cred_hist_length: 3,
  };

  const numericFields = [
    "person_age",
    "person_income",
    "person_emp_length",
    "loan_amnt",
    "loan_int_rate",
    "loan_percent_income",
    "cb_person_cred_hist_length",
  ];

  const [formData, setFormData] = useState(initialValues);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => {
    const { name, value } = e.target;

    setFormData((previous) => ({
      ...previous,
      [name]: numericFields.includes(name)
        ? value === ""
          ? ""
          : Number(value)
        : value,
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    setLoading(true);
    setResult(null);

    try {
      const response = await api.post(
        "/api/v1/credit-risk/predict",
        formData
      );

      setResult(response.data);

      toast.success("Credit risk prediction completed!");

    } catch (err) {
      console.error(err);

      toast.error(
        err.response?.data?.detail ||
        "Credit risk prediction failed."
      );

    } finally {
      setLoading(false);
    }
  };

  return (
    <div>

      <PageHeading
        title="Credit Risk Assessment"
        description="Evaluate loan applicants using your trained machine learning pipeline."
      />

      <form onSubmit={handleSubmit}>

        <div className="bg-slate-900 border border-slate-800 rounded-2xl p-6">

          <h3 className="font-semibold mb-6">
            Applicant Information
          </h3>

          <div className="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-3 gap-5">

            <InputField
              label="Applicant Age"
              name="person_age"
              value={formData.person_age}
              onChange={handleChange}
            />

            <InputField
              label="Annual Income"
              name="person_income"
              value={formData.person_income}
              onChange={handleChange}
            />

            <SelectField
              label="Home Ownership"
              name="person_home_ownership"
              value={formData.person_home_ownership}
              onChange={handleChange}
              options={["RENT", "OWN", "MORTGAGE", "OTHER"]}
            />

            <InputField
              label="Employment Length (Years)"
              name="person_emp_length"
              value={formData.person_emp_length}
              onChange={handleChange}
            />

            <SelectField
              label="Loan Intent"
              name="loan_intent"
              value={formData.loan_intent}
              onChange={handleChange}
              options={[
                "PERSONAL",
                "EDUCATION",
                "MEDICAL",
                "VENTURE",
                "HOMEIMPROVEMENT",
                "DEBTCONSOLIDATION",
              ]}
            />

            <SelectField
              label="Loan Grade"
              name="loan_grade"
              value={formData.loan_grade}
              onChange={handleChange}
              options={["A", "B", "C", "D", "E", "F", "G"]}
            />

            <InputField
              label="Loan Amount"
              name="loan_amnt"
              value={formData.loan_amnt}
              onChange={handleChange}
            />

            <InputField
              label="Loan Interest Rate (%)"
              name="loan_int_rate"
              value={formData.loan_int_rate}
              onChange={handleChange}
            />

            <InputField
              label="Loan Percent Income"
              name="loan_percent_income"
              value={formData.loan_percent_income}
              onChange={handleChange}
            />

            <SelectField
              label="Previous Default"
              name="cb_person_default_on_file"
              value={formData.cb_person_default_on_file}
              onChange={handleChange}
              options={["N", "Y"]}
            />

            <InputField
              label="Credit History Length"
              name="cb_person_cred_hist_length"
              value={formData.cb_person_cred_hist_length}
              onChange={handleChange}
            />

          </div>

          <button
            type="submit"
            disabled={loading}
            className="mt-8 w-full sm:w-auto bg-cyan-500 hover:bg-cyan-400 disabled:opacity-50 text-slate-950 font-semibold px-7 py-3 rounded-xl"
          >
            {loading ? "Assessing..." : "Assess Credit Risk"}
          </button>

        </div>

      </form>

      {result && (

        <div className="bg-slate-900 border border-slate-800 rounded-2xl p-6 mt-8">

          <h3 className="font-semibold text-lg mb-6">
            Credit Risk Assessment Results
          </h3>

          <div className="grid grid-cols-1 sm:grid-cols-3 gap-5">

            <ResultCard
              title="Default Probability"
              value={formatPercentage(result.default_percentage)}
              color="text-cyan-400"
            />

            <ResultCard
              title="Risk Level"
              value={result.risk_level}
              color={
                result.risk_level === "HIGH"
                  ? "text-red-400"
                  : result.risk_level === "MEDIUM"
                  ? "text-amber-400"
                  : "text-green-400"
              }
            />

            <ResultCard
              title="Prediction"
              value={result.prediction_label}
              color={
                result.prediction === 1
                  ? "text-red-400"
                  : "text-green-400"
              }
            />

          </div>

        </div>

      )}

    </div>
  );
}

/* =========================================================
   AI FINANCIAL ANALYST
========================================================= */

function AIAnalystPage() {
  const [question, setQuestion] = useState("");

  const [messages, setMessages] = useState([
    {
      role: "assistant",
      content:
        "Hello! I'm FinSight AI. Ask me about your transactions, customers, merchants or financial performance.",
    },
  ]);

  const [loading, setLoading] = useState(false);

  const [sessionId] = useState(() => {
    let id = localStorage.getItem("finsight_session_id");

    if (!id) {
      id = `finsight_${Date.now()}`;
      localStorage.setItem("finsight_session_id", id);
    }

    return id;
  });

  const sendMessage = async (e) => {
    e.preventDefault();

    if (!question.trim() || loading) return;

    const userQuestion = question.trim();

    setMessages((previous) => [
      ...previous,
      {
        role: "user",
        content: userQuestion,
      },
    ]);

    setQuestion("");
    setLoading(true);

    try {
      const response = await api.post(
        "/api/v1/analyst/ask",
        {
          question: userQuestion,
          session_id: sessionId,
          }
        
        
      );

      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          content: response.data.answer,
        },
      ]);

    } catch (err) {
      console.error(err);

      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          content:
            err.response?.data?.detail ||
            "Unable to connect to the AI Financial Analyst. Please check whether your backend and Ollama are running.",
        },
      ]);

    } finally {
      setLoading(false);
    }
  };

  return (
    <div>

      <PageHeading
        title="AI Financial Analyst"
        description="Ask questions about your financial transaction database."
      />

      <div className="bg-slate-900 border border-slate-800 rounded-2xl overflow-hidden">

        <div className="p-5 border-b border-slate-800 flex items-center gap-3">

          <div className="w-11 h-11 rounded-full bg-cyan-500/10 flex items-center justify-center">
            <Bot className="text-cyan-400" size={25} />
          </div>

          <div>

            <h3 className="font-semibold">
              FinSight AI Assistant
            </h3>

            <p className="text-xs text-green-400">
              Local AI Financial Analyst
            </p>

          </div>

        </div>

        <div className="h-[480px] overflow-y-auto p-5 space-y-5">

          {messages.map((message, index) => (

            <div
              key={index}
              className={`flex ${
                message.role === "user"
                  ? "justify-end"
                  : "justify-start"
              }`}
            >

              <div
                className={`max-w-[85%] rounded-2xl p-4 text-sm whitespace-pre-wrap ${
                  message.role === "user"
                    ? "bg-cyan-500 text-slate-950"
                    : "bg-slate-800 text-slate-200"
                }`}
              >
                {message.content}
              </div>

            </div>

          ))}

          {loading && (

            <div className="bg-slate-800 text-slate-400 rounded-xl p-4 w-fit text-sm">
              FinSight AI is thinking...
            </div>

          )}

        </div>

        <form
          onSubmit={sendMessage}
          className="p-4 border-t border-slate-800 flex gap-3"
        >

          <input
            type="text"
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            placeholder="Ask about your financial transactions..."
            className="flex-1 bg-slate-800 border border-slate-700 rounded-xl px-4 py-3 text-sm outline-none focus:border-cyan-500"
          />

          <button
            type="submit"
            disabled={loading || !question.trim()}
            className="bg-cyan-500 hover:bg-cyan-400 disabled:opacity-50 text-slate-950 px-5 rounded-xl"
          >
            <Send size={19} />
          </button>

        </form>

      </div>

    </div>
  );
}

/* =========================================================
   REUSABLE COMPONENTS
========================================================= */

function KpiCard({ title, value, subtitle, icon: Icon }) {
  return (
    <div className="bg-slate-900 border border-slate-800 rounded-2xl p-5 hover:border-cyan-500/40 transition">

      <div className="flex justify-between items-center">

        <p className="text-sm text-slate-400">
          {title}
        </p>

        <div className="p-3 bg-cyan-500/10 rounded-xl">
          <Icon size={21} className="text-cyan-400" />
        </div>

      </div>

      <h2 className="text-2xl xl:text-3xl font-bold mt-5 break-words">
        {value}
      </h2>

      <p className="text-xs text-slate-500 mt-2">
        {subtitle}
      </p>

    </div>
  );
}

function ChartCard({ title, children }) {
  return (
    <div className="bg-slate-900 border border-slate-800 rounded-2xl p-6">

      <h3 className="text-lg font-semibold mb-6">
        {title}
      </h3>

      <div className="h-80 w-full">
        {children}
      </div>

    </div>
  );
}

function CustomTooltip({ active, payload, label }) {
  if (!active || !payload || !payload.length) {
    return null;
  }

  return (
    <div className="bg-slate-950 border border-slate-700 rounded-xl p-3 shadow-xl">

      <p className="text-sm font-semibold mb-2">
        {label}
      </p>

      {payload.map((item, index) => (

        <p
          key={index}
          className="text-xs mt-1"
          style={{ color: item.color }}
        >
          {item.name}: {
            item.name?.toLowerCase().includes("amount")
              ? formatCurrency(item.value)
              : formatNumber(item.value)
          }
        </p>

      ))}

    </div>
  );
}

function PageHeading({ title, description }) {
  return (
    <div className="mb-8">

      <h1 className="text-2xl font-bold">
        {title}
      </h1>

      <p className="text-sm text-slate-400 mt-2">
        {description}
      </p>

    </div>
  );
}

function InputField({ label, name, value, onChange }) {
  return (
    <div>

      <label className="block text-sm text-slate-400 mb-2">
        {label}
      </label>

      <input
        type="number"
        step="any"
        name={name}
        value={value}
        onChange={onChange}
        required
        className="w-full bg-slate-800 border border-slate-700 rounded-xl px-4 py-3 text-white outline-none focus:border-cyan-500"
      />

    </div>
  );
}

function SelectField({
  label,
  name,
  value,
  onChange,
  options,
}) {
  return (
    <div>

      <label className="block text-sm text-slate-400 mb-2">
        {label}
      </label>

      <select
        name={name}
        value={value}
        onChange={onChange}
        className="w-full bg-slate-800 border border-slate-700 rounded-xl px-4 py-3 text-white outline-none focus:border-cyan-500"
      >

        {options.map((option) => (

          <option key={option} value={option}>
            {option}
          </option>

        ))}

      </select>

    </div>
  );
}

function ResultCard({ title, value, color }) {
  return (
    <div className="bg-slate-800 rounded-xl p-5">

      <p className="text-sm text-slate-400 mb-3">
        {title}
      </p>

      <h2 className={`text-xl font-bold break-words ${color}`}>
        {value}
      </h2>

    </div>
  );
}

function DataTable({
  title,
  icon: Icon,
  columns,
  data,
  currencyColumns = [],
}) {
  return (
    <div className="bg-slate-900 border border-slate-800 rounded-2xl p-6 overflow-hidden">

      <div className="flex items-center gap-3 mb-5">

        <Icon className="text-cyan-400" size={21} />

        <h3 className="font-semibold">
          {title}
        </h3>

      </div>

      <div className="overflow-x-auto">

        <table className="w-full text-sm text-left">

          <thead>

            <tr className="text-slate-400 border-b border-slate-800">

              {columns.map(([key, label]) => (

                <th
                  key={key}
                  className="py-3 px-3 font-medium whitespace-nowrap"
                >
                  {label}
                </th>

              ))}

            </tr>

          </thead>

          <tbody>

            {data.length === 0 ? (

              <tr>

                <td
                  colSpan={columns.length}
                  className="text-center py-8 text-slate-500"
                >
                  No data available
                </td>

              </tr>

            ) : (

              data.map((row, index) => (

                <tr
                  key={index}
                  className="border-b border-slate-800/70 hover:bg-slate-800/40"
                >

                  {columns.map(([key]) => (

                    <td
                      key={key}
                      className="py-3 px-3 text-slate-300 whitespace-nowrap"
                    >
                      {currencyColumns.includes(key)
                        ? formatCurrency(row[key])
                        : typeof row[key] === "number"
                        ? formatNumber(row[key])
                        : row[key] ?? "--"}
                    </td>

                  ))}

                </tr>

              ))

            )}

          </tbody>

        </table>

      </div>

    </div>
  );
}

function Loading() {
  return (
    <div className="flex items-center justify-center py-20 text-slate-400">

      <RefreshCw className="animate-spin mr-3" />

      Loading analytics...

    </div>
  );
}

export default App;
