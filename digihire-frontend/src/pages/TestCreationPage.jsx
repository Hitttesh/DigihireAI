//digihire-frontend/src/pages/TestCreationPage.jsx
import React, { useEffect, useState } from "react";
import axios from "axios";
import CreateTestModal from "../components/CreateTestModal";
import { useNavigate } from "react-router-dom";

const API = "http://127.0.0.1:8000";

export default function TestCreationPage() {
  const [tests, setTests] = useState([]);
  const [open, setOpen] = useState(false);
  const navigate = useNavigate();

  // ===============================
  // FETCH ALL TESTS
  // ===============================
  const fetchTests = async () => {
    try {
      const res = await axios.get(`${API}/coding/tests/`);
      setTests(res.data);
    } catch (err) {
      console.error("Failed to fetch tests:", err);
    }
  };

  useEffect(() => {
    fetchTests();
  }, []);

  return (
    <div className="p-6">
      {/* HEADER */}
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-2xl font-bold">My Tests</h1>

        <button
          onClick={() => setOpen(true)}
          className="bg-orange-500 text-white px-4 py-2 rounded hover:bg-orange-600"
        >
          Create New Test
        </button>
      </div>

      {/* TEST LIST */}
      <div className="space-y-4">
        {tests.length === 0 && (
          <p className="text-gray-500 text-sm">No tests created yet.</p>
        )}

        {tests.map((t) => {
          const codingCount = Array.isArray(t.coding_question_ids)
            ? t.coding_question_ids.length
            : 0;

          const mcqCount = Array.isArray(t.mcq_questions)
            ? t.mcq_questions.length
            : 0;

          return (
            <div
              key={t.id}
              className="border p-4 rounded flex justify-between items-center bg-white shadow-sm"
            >
              {/* LEFT */}
              <div>
                <h2 className="text-lg font-semibold">{t.title}</h2>

                <p className="text-sm text-gray-500">
                  Coding: {codingCount}
                  {" | "}
                  MCQ: {mcqCount}
                  {" | "}
                  Duration: {t.duration_minutes} min
                </p>

                <p className="text-xs text-gray-400">
                  Updated:{" "}
                  {new Date(t.updated_at || t.created_at).toLocaleString()}
                </p>
              </div>

              {/* RIGHT */}
              <div className="text-sm text-right space-y-1">
                <span className="px-2 py-1 bg-green-100 text-green-700 rounded block">
                  {t.status}
                </span>

                <div>📩 {t.invites} Invites</div>
                <div>📊 {t.reports} Reports</div>

                <div className="flex gap-3 mt-2 justify-end">
                  <button
                    onClick={() => navigate(`/my-questions/${t.id}`)}
                    className="text-blue-600 underline text-sm"
                  >
                    Edit Test
                  </button>

                  <button
                    onClick={() => navigate(`/tests/${t.id}/questions`)}
                    className="text-purple-600 underline text-sm"
                  >
                    View Questions
                  </button>
                </div>
              </div>
            </div>
          );
        })}
      </div>

      {/* CREATE TEST MODAL */}
      {open && (
        <CreateTestModal
          onClose={() => {
            setOpen(false);
            fetchTests();
          }}
        />
      )}
    </div>
  );
}
