"use client";

import React, { useState, useMemo, useEffect } from "react";
import { useRouter } from "next/navigation";
import { Search, Plus, ChevronDown } from "lucide-react";

export default function LeadsPage() {
  const router = useRouter();
  const [leads, setLeads] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [searchTerm, setSearchTerm] = useState("");
  const [interestFilter, setInterestFilter] = useState<
    "HOT" | "WARM" | "COLD" | "all" | "sin_analizar"
  >("all");
  const [statusFilter, setStatusFilter] = useState<string>("all");
  const [sortBy, setSortBy] = useState<"interest" | "recent" | "name">(
    "interest"
  );

  useEffect(() => {
    async function fetchLeads() {
      try {
        const res = await fetch(
          "https://leadmind-hackaton.onrender.com/leads/?offset=0&limit=20",
          { headers: { accept: "application/json" } }
        );
        if (!res.ok) throw new Error(`Error ${res.status}`);
        const data = await res.json();
        setLeads(data);
      } catch (err: any) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }
    fetchLeads();
  }, []);

  // Basic helpers
  const formatTimestamp = (dateStr?: string) => {
    if (!dateStr) return "-";
    return new Date(dateStr).toLocaleString("es-PE", {
      dateStyle: "short",
      timeStyle: "short",
    });
  };

  const getStatusLabel = (status: string) => {
    switch (status) {
      case "nuevo":
        return "Nuevo";
      case "en_conversacion":
        return "En conversación";
      case "calificado":
        return "Calificado";
      case "cerrado":
        return "Cerrado";
      default:
        return "Desconocido";
    }
  };

  const getScoringLabel = (score: number | null | undefined) => {
    if (score == null) return "⏳ Sin analizar";
    if (score >= 75) return "🔥 HOT";
    if (score >= 40) return "☀️ WARM";
    return "❄️ COLD";
  };

  const getScoringColor = (score: number | null | undefined) => {
    if (score == null) return "border-gray-300 text-gray-500 bg-gray-50";
    if (score >= 75) return "border-red-500 text-red-600 bg-red-50";
    if (score >= 40) return "border-yellow-500 text-yellow-600 bg-yellow-50";
    return "border-blue-500 text-blue-600 bg-blue-50";
  };

  // Filtering + sorting
  const filteredLeads = useMemo(() => {
    let filtered = leads.filter((lead) => {
      const matchesSearch =
        lead.name?.toLowerCase().includes(searchTerm.toLowerCase()) ||
        lead.phone_number?.includes(searchTerm) ||
        lead.email?.toLowerCase().includes(searchTerm.toLowerCase());

      const matchesInterest =
        interestFilter === "all" ||
        (interestFilter === "sin_analizar" && lead.scoring == null) ||
        (interestFilter === "HOT" && lead.scoring >= 75) ||
        (interestFilter === "WARM" &&
          lead.scoring >= 40 &&
          lead.scoring < 75) ||
        (interestFilter === "COLD" && lead.scoring < 40);
      const matchesStatus =
        statusFilter === "all" || lead.status === statusFilter;

      return matchesSearch && matchesInterest && matchesStatus;
    });

    filtered.sort((a, b) => {
      if (sortBy === "interest") {
        return (b.scoring ?? 0) - (a.scoring ?? 0);
      }
      if (sortBy === "recent") {
        return (
          new Date(b.created_time_utc).getTime() -
          new Date(a.created_time_utc).getTime()
        );
      }
      if (sortBy === "name") return a.name.localeCompare(b.name);
      return 0;
    });

    return filtered;
  }, [leads, searchTerm, interestFilter, statusFilter, sortBy]);

  const handleLeadClick = (leadId: number) => {
    router.push(`/conversaciones/${leadId}`);
  };

  if (loading) return <p className="p-8">Cargando leads...</p>;
  if (error) return <p className="p-8 text-red-500">Error: {error}</p>;

  return (
    <>
      {/* Header */}
      <div className="bg-white border-b px-8 py-6">
        <div className="flex items-center justify-between mb-6">
          <div>
            <h1 className="text-3xl font-bold text-gray-900 mb-2">Leads</h1>
            <p className="text-sm text-gray-600">
              {filteredLeads.length} leads encontrados
            </p>
          </div>
          <button className="flex items-center gap-2 px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors font-medium">
            <Plus size={20} />
            Nuevo Lead
          </button>
        </div>

        {/* Search bar */}
        <div className="relative mb-4">
          <Search
            className="absolute left-3 top-1/2 -translate-y-1/2 text-gray-400"
            size={20}
          />
          <input
            type="text"
            placeholder="Buscar por nombre, teléfono o email..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            className="pl-10 pr-4 py-2 border border-gray-300 rounded-lg w-full focus:outline-none focus:ring-2 focus:ring-blue-500 text-black"
          />
        </div>

        {/* Filters */}
        <div className="flex gap-3 flex-wrap">
          <div className="relative">
            <select
              value={interestFilter}
              onChange={(e) => setInterestFilter(e.target.value as any)}
              className="appearance-none px-4 py-2 pr-10 border border-gray-300 rounded-lg hover:bg-gray-50 transition-colors cursor-pointer focus:outline-none focus:ring-2 focus:ring-blue-500 text-black"
            >
              <option value="all">Todos los niveles</option>
              <option value="HOT">🔥 HOT - Alto interés</option>
              <option value="WARM">☀️ WARM - Interés medio</option>
              <option value="COLD">❄️ COLD - Interés bajo</option>
              <option value="sin_analizar">⏳ Sin analizar</option>
            </select>
            <ChevronDown
              className="absolute right-3 top-1/2 -translate-y-1/2 text-gray-400 pointer-events-none"
              size={16}
            />
          </div>

          <div className="relative">
            <select
              value={statusFilter}
              onChange={(e) => setStatusFilter(e.target.value)}
              className="appearance-none px-4 py-2 pr-10 border border-gray-300 rounded-lg hover:bg-gray-50 transition-colors cursor-pointer focus:outline-none focus:ring-2 focus:ring-blue-500 text-black"
            >
              <option value="all">Todos los estados</option>
              <option value="nuevo">Nuevo</option>
              <option value="en_conversacion">En conversación</option>
              <option value="calificado">Calificado</option>
              <option value="cerrado">Cerrado</option>
            </select>
            <ChevronDown
              className="absolute right-3 top-1/2 -translate-y-1/2 text-gray-400 pointer-events-none"
              size={16}
            />
          </div>

          <div className="relative">
            <select
              value={sortBy}
              onChange={(e) => setSortBy(e.target.value as any)}
              className="appearance-none px-4 py-2 pr-10 border border-gray-300 rounded-lg hover:bg-gray-50 transition-colors cursor-pointer focus:outline-none focus:ring-2 focus:ring-blue-500 text-black"
            >
              <option value="interest">Ordenar por interés</option>
              <option value="recent">Más recientes</option>
              <option value="name">Nombre A-Z</option>
            </select>
            <ChevronDown
              className="absolute right-3 top-1/2 -translate-y-1/2 text-gray-400 pointer-events-none"
              size={16}
            />
          </div>
        </div>
      </div>

      {/* Table */}
      <div className="flex-1 overflow-auto">
        <table className="w-full">
          <thead className="bg-gray-50 sticky top-0">
            <tr className="text-left">
              <th className="px-8 py-4 font-semibold text-gray-700">Nombre</th>
              <th className="px-8 py-4 font-semibold text-gray-700">
                Contacto
              </th>
              <th className="px-8 py-4 font-semibold text-gray-700">Creado</th>
              <th className="px-8 py-4 font-semibold text-gray-700 text-center">
                Nivel de Interés
              </th>
              <th className="px-8 py-4 font-semibold text-gray-700">Estado</th>
              <th className="px-8 py-4 font-semibold text-gray-700">
                Analizado
              </th>
            </tr>
          </thead>
          <tbody className="bg-white">
            {filteredLeads.length === 0 ? (
              <tr>
                <td
                  colSpan={6}
                  className="px-8 py-12 text-center text-gray-500"
                >
                  No se encontraron leads con los filtros seleccionados
                </td>
              </tr>
            ) : (
              filteredLeads.map((lead) => (
                <tr
                  key={lead.id}
                  onClick={() => handleLeadClick(lead.id)}
                  className="border-b hover:bg-blue-50 cursor-pointer transition-colors"
                >
                  <td className="px-8 py-4">
                    <div className="flex items-center gap-3">
                      <div className="w-10 h-10 bg-gradient-to-br from-blue-500 to-purple-600 rounded-full flex items-center justify-center text-white font-semibold">
                        {lead.name?.charAt(0) || "?"}
                      </div>
                      <span className="font-medium text-gray-900">
                        {lead.name || "Sin nombre"}
                      </span>
                    </div>
                  </td>
                  <td className="px-8 py-4">
                    <div className="text-sm">
                      <div className="text-gray-900">{lead.phone_number}</div>
                      {lead.email && (
                        <div className="text-gray-500">{lead.email}</div>
                      )}
                    </div>
                  </td>
                  <td className="px-8 py-4 text-gray-600 text-sm">
                    {formatTimestamp(lead.created_time_utc)}
                  </td>
                  <td className="px-8 py-4">
                    <div className="flex justify-center">
                      <span
                        className={`px-4 py-2 rounded-lg border-2 text-sm font-bold ${getScoringColor(
                          lead.scoring
                        )}`}
                      >
                        {getScoringLabel(lead.scoring)}{" "}
                        {lead.scoring != null && `(${lead.scoring})`}
                      </span>
                    </div>
                  </td>
                  <td className="px-8 py-4">
                    <span
                      className={`inline-block px-3 py-1 rounded-full text-sm font-medium ${
                        lead.status === "nuevo"
                          ? "bg-blue-100 text-blue-700"
                          : lead.status === "en_conversacion"
                          ? "bg-purple-100 text-purple-700"
                          : lead.status === "calificado"
                          ? "bg-green-100 text-green-700"
                          : "bg-gray-100 text-gray-700"
                      }`}
                    >
                      {getStatusLabel(lead.status)}
                    </span>
                  </td>
                  <td className="px-8 py-4 text-gray-600 text-sm">
                    {formatTimestamp(lead.analyzed_at_utc)}
                  </td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>
    </>
  );
}
