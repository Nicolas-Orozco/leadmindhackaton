"use client";

import React, { useState, useEffect } from "react";
import { useRouter } from "next/navigation";
import { Search, ChevronDown } from "lucide-react";
import {
  InterestLevel,
  getInterestLevelLabel,
  getInterestLevelColor,
  getStatusLabel,
  formatTimestamp,
} from "@/data/mockData";

interface LeadFromAPI {
  id: number;
  name: string | null;
  email: string | null;
  phone_number: string;
  scoring: number;
  lead_resume: string;
  interest_level: InterestLevel | null;
  analyzed_at_utc: string | null;
  status: string;
  created_time_utc: string;
  messages: {
    id: number;
    lead_id: number;
    text: string;
    sender: "client" | "agent";
    timestamp: string;
  }[];
}

export default function ConversacionesPage() {
  const router = useRouter();
  const [leads, setLeads] = useState<LeadFromAPI[]>([]);
  const [searchTerm, setSearchTerm] = useState("");
  const [interestFilter, setInterestFilter] = useState<
    InterestLevel | "all" | "sin_analizar"
  >("all");
  const [loading, setLoading] = useState(true);

  // Fetch leads from API
  useEffect(() => {
    const fetchLeads = async () => {
      try {
        const res = await fetch(
          "https://leadmind-hackaton.onrender.com/leads/?offset=0&limit=20"
        );
        if (!res.ok) throw new Error("Error al obtener los leads");
        const data = await res.json();
        setLeads(data);
      } catch (err) {
        console.error(err);
      } finally {
        setLoading(false);
      }
    };
    fetchLeads();
  }, []);

  const filteredLeads = leads.filter((lead) => {
    const matchesSearch =
      (lead.name || "Desconocido")
        .toLowerCase()
        .includes(searchTerm.toLowerCase()) ||
      lead.phone_number.toLowerCase().includes(searchTerm.toLowerCase());
    const matchesInterest =
      interestFilter === "all" ||
      (interestFilter === "sin_analizar" && lead.interest_level === null) ||
      (interestFilter !== "sin_analizar" &&
        lead.interest_level === interestFilter);
    return matchesSearch && matchesInterest;
  });

  const handleLeadClick = (leadId: number) => {
    router.push(`/conversaciones/${leadId}`);
  };

  return (
    <div className="flex-1 flex flex-col overflow-hidden bg-white">
      {/* Header */}
      <div className="border-b px-8 py-6">
        <h1 className="text-3xl font-bold text-gray-900 mb-4">
          Conversaciones
        </h1>

        {/* Search */}
        <div className="relative mb-4">
          <Search
            className="absolute left-3 top-1/2 -translate-y-1/2 text-gray-400"
            size={20}
          />
          <input
            type="text"
            placeholder="Buscar conversación..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            className="pl-10 pr-4 py-2 border border-gray-300 rounded-lg w-full focus:outline-none focus:ring-2 focus:ring-blue-500 text-black"
          />
        </div>

        {/* Filters */}
        <div className="flex gap-3">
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
        </div>
      </div>

      {/* List */}
      <div className="flex-1 overflow-auto">
        {loading ? (
          <div className="flex items-center justify-center h-full">
            <p className="text-gray-400">Cargando conversaciones...</p>
          </div>
        ) : filteredLeads.length === 0 ? (
          <div className="flex items-center justify-center h-full">
            <p className="text-gray-400">No se encontraron conversaciones</p>
          </div>
        ) : (
          <div className="divide-y">
            {filteredLeads.map((lead) => (
              <div
                key={lead.id}
                onClick={() => handleLeadClick(lead.id)}
                className="p-6 hover:bg-blue-50 cursor-pointer transition-colors"
              >
                <div className="flex items-start justify-between">
                  <div className="flex items-start gap-4 flex-1">
                    <div className="w-12 h-12 bg-gradient-to-br from-blue-500 to-purple-600 rounded-full flex items-center justify-center text-white font-semibold text-lg flex-shrink-0">
                      {(lead.name || "N").charAt(0)}
                    </div>
                    <div className="flex-1 min-w-0">
                      <div className="flex items-center gap-3 mb-2">
                        <h3 className="font-semibold text-gray-900 text-lg">
                          {lead.name || "Sin nombre"}
                        </h3>
                        {lead.interest_level && (
                          <span
                            className={`px-3 py-1 rounded-lg text-xs font-bold ${getInterestLevelColor(
                              lead.interest_level
                            )}`}
                          >
                            {lead.interest_level}
                          </span>
                        )}
                      </div>
                      <p className="text-sm text-gray-600 mb-1">
                        {lead.phone_number.replace("whatsapp:", "").trim()}
                      </p>
                      <p className="text-sm text-gray-500 mb-2 line-clamp-2">
                        {lead.lead_resume || "Sin resumen disponible"}
                      </p>
                      <div className="flex gap-2 flex-wrap">
                        <span
                          className={`inline-block px-2 py-1 rounded text-xs font-medium ${
                            lead.status === "nuevo"
                              ? "bg-blue-100 text-blue-700"
                              : lead.status === "en_conversacion"
                              ? "bg-purple-100 text-purple-700"
                              : lead.status === "calificado"
                              ? "bg-green-100 text-green-700"
                              : "bg-gray-100 text-gray-700"
                          }`}
                        >
                          {getStatusLabel((lead.status as any) || "cerrado")}
                        </span>
                        <span className="inline-block px-2 py-1 bg-gray-100 text-gray-600 rounded text-xs">
                          Creado {formatTimestamp(lead.created_time_utc)}
                        </span>
                        {lead.analyzed_at_utc && (
                          <span className="inline-block px-2 py-1 bg-gray-100 text-gray-600 rounded text-xs">
                            Analizado {formatTimestamp(lead.analyzed_at_utc)}
                          </span>
                        )}
                      </div>
                    </div>
                  </div>

                  {/* WhatsApp link */}
                  <a
                    href={`https://wa.me/${lead.phone_number
                      .replace(/\s+/g, "")
                      .replace("whatsapp:", "")
                      .replace("+", "")}`}
                    target="_blank"
                    rel="noopener noreferrer"
                    onClick={(e) => e.stopPropagation()}
                    className="flex-shrink-0 p-3 bg-green-500 hover:bg-green-600 text-white rounded-lg transition-colors shadow-sm"
                    title="Abrir en WhatsApp"
                  >
                    <svg viewBox="0 0 24 24" className="w-5 h-5 fill-current">
                      <path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z" />
                    </svg>
                  </a>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
