"use client";

import React, { useState, useEffect } from "react";
import { useParams, useRouter } from "next/navigation";
import { ArrowLeft, Phone, Mail, MessageSquare } from "lucide-react";
import {
  InterestLevel,
  getInterestLevelLabel,
  getInterestLevelColor,
  getStatusLabel,
  formatTimestamp,
} from "@/data/mockData";

interface Message {
  id: number;
  lead_id: number;
  text: string;
  sender: "client" | "assistant";
  timestamp: string;
}

interface Lead {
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
  messages: Message[];
}

export default function ConversacionDetallePage() {
  const params = useParams();
  const router = useRouter();
  const leadId = parseInt(params.id as string);

  const [lead, setLead] = useState<Lead | null>(null);
  const [loading, setLoading] = useState(true);
  const [interestLevel, setInterestLevel] = useState<InterestLevel | null>(
    null
  );

  // Fetch lead + messages
  useEffect(() => {
    const fetchLead = async () => {
      try {
        const res = await fetch(
          `https://leadmind-hackaton.onrender.com/leads/{id}?lead_id=${leadId}`
        );

        if (!res.ok) throw new Error("Error al obtener el lead");

        const data = await res.json();
        setLead(data);
      } catch (error) {
        console.error("Error al obtener el lead", error);
      } finally {
        setLoading(false);
      }
    };

    fetchLead();
  }, [leadId]);

  const handleActualizarInteres = async () => {
    if (!lead) return;
    try {
      await fetch(`https://leadmind-hackaton.onrender.com/leads/${lead.id}`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ interest_level: interestLevel }),
      });
      console.log("Nivel de interés actualizado:", interestLevel);
    } catch (err) {
      console.error("Error al actualizar interés:", err);
    }
  };

  const formatMessageTime = (timestamp: string) => {
    const date = new Date(timestamp);
    return date.toLocaleTimeString("es-PE", {
      hour: "2-digit",
      minute: "2-digit",
    });
  };

  if (loading) {
    return (
      <div className="flex-1 flex items-center justify-center bg-white">
        <p className="text-gray-400">Cargando conversación...</p>
      </div>
    );
  }

  if (!lead) {
    return (
      <div className="flex-1 flex items-center justify-center bg-white">
        <div className="text-center">
          <h2 className="text-2xl font-bold text-gray-900 mb-2">
            Conversación no encontrada
          </h2>
          <button
            onClick={() => router.push("/conversaciones")}
            className="text-blue-600 hover:text-blue-700"
          >
            Volver a conversaciones
          </button>
        </div>
      </div>
    );
  }

  const mensajes = lead.messages || [];

  return (
    <div className="flex-1 flex overflow-hidden">
      {/* Chat Panel */}
      <div className="flex-1 flex flex-col bg-white">
        {/* Header */}
        <div className="border-b px-6 py-4">
          <div className="flex items-center gap-4 mb-4">
            <button
              onClick={() => router.push("/conversaciones")}
              className="p-2 hover:bg-gray-100 rounded-lg transition-colors text-black"
            >
              <ArrowLeft size={20} />
            </button>
            <div className="w-12 h-12 bg-gradient-to-br from-blue-500 to-purple-600 rounded-full flex items-center justify-center text-white font-semibold text-lg">
              {(lead.name || "N").charAt(0)}
            </div>
            <div className="flex-1">
              <div className="flex items-center gap-3">
                <h2 className="text-xl font-bold text-gray-900">
                  {lead.name || "Sin nombre"}
                </h2>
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
              <p className="text-sm text-gray-600">
                {getInterestLevelLabel(lead.interest_level)}
              </p>
            </div>
            <div className="flex items-center gap-3">
              <a
                href={`tel:${lead.phone_number}`}
                className="p-2 hover:bg-gray-100 rounded-lg transition-colors"
                title="Llamar"
              >
                <Phone size={20} className="text-gray-600" />
              </a>
              {lead.email && (
                <a
                  href={`mailto:${lead.email}`}
                  className="p-2 hover:bg-gray-100 rounded-lg transition-colors"
                  title="Enviar email"
                >
                  <Mail size={20} className="text-gray-600" />
                </a>
              )}
            </div>
          </div>
        </div>

        {/* Mensajes */}
        <div className="flex-1 overflow-auto p-6 bg-gray-50">
          {mensajes.length === 0 ? (
            <div className="flex items-center justify-center h-full">
              <div className="text-center">
                <MessageSquare
                  size={48}
                  className="text-gray-300 mx-auto mb-4"
                />
                <p className="text-gray-400">No hay mensajes aún</p>
                <p className="text-sm text-gray-400 mt-2">
                  Este lead fue creado {formatTimestamp(lead.created_time_utc)}
                </p>
              </div>
            </div>
          ) : (
            <div className="space-y-4 max-w-4xl mx-auto">
              {mensajes.map((mensaje) => (
                <div
                  key={mensaje.id}
                  className={`flex ${
                    mensaje.sender === "assistant"
                      ? "justify-end"
                      : "justify-start"
                  }`}
                >
                  <div
                    className={`max-w-md px-4 py-3 rounded-lg ${
                      mensaje.sender === "assistant"
                        ? "bg-blue-600 text-white"
                        : "bg-white border border-gray-200 text-gray-900 shadow-sm"
                    }`}
                  >
                    <p className="text-sm leading-relaxed">{mensaje.text}</p>
                    <p
                      className={`text-xs mt-2 ${
                        mensaje.sender === "assistant"
                          ? "text-blue-100"
                          : "text-gray-500"
                      }`}
                    >
                      {formatMessageTime(mensaje.timestamp)}
                    </p>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>

        {/* WhatsApp Footer */}
        <div className="border-t p-4 bg-gray-50">
          <div className="max-w-4xl mx-auto">
            <div className="flex items-center justify-between p-4 bg-white border border-gray-200 rounded-lg">
              <div className="flex items-center gap-3">
                <div className="w-10 h-10 bg-gray-100 rounded-full flex items-center justify-center">
                  <MessageSquare size={20} className="text-gray-400" />
                </div>
                <div>
                  <p className="text-sm font-medium text-gray-900">
                    Conversación sincronizada desde WhatsApp
                  </p>
                  <p className="text-xs text-gray-500">
                    Para responder, usa WhatsApp directamente
                  </p>
                </div>
              </div>
              <a
                href={`https://wa.me/${lead.phone_number
                  .replace(/\s+/g, "")
                  .replace("+", "")}`}
                target="_blank"
                rel="noopener noreferrer"
                className="flex items-center gap-2 px-6 py-3 bg-green-500 hover:bg-green-600 text-white rounded-lg font-medium transition-colors shadow-sm"
              >
                <svg viewBox="0 0 24 24" className="w-5 h-5 fill-current">
                  <path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347Z" />
                </svg>
                Abrir en WhatsApp
              </a>
            </div>
          </div>
        </div>
      </div>

      {/* Side Panel */}
      <div className="w-96 bg-white border-l overflow-auto">
        <div className="p-6">
          <h3 className="text-lg font-bold text-gray-900 mb-6">
            Información del Lead
          </h3>

          {/* Nivel de Interés */}
          <div className="mb-6 p-4 bg-gray-50 rounded-lg">
            <div className="flex items-center justify-between mb-4">
              <span className="text-sm font-semibold text-gray-700">
                Nivel de Interés
              </span>
              {lead.interest_level && (
                <span
                  className={`px-4 py-2 rounded-lg border-2 text-sm font-bold ${getInterestLevelColor(
                    lead.interest_level
                  )}`}
                >
                  {lead.interest_level}
                </span>
              )}
            </div>

            <div className="space-y-3">
              <label className="text-xs text-gray-600 block">
                Calificar nivel de interés:
              </label>
              <div className="grid grid-cols-3 gap-2">
                {["HOT", "WARM", "COLD"].map((level) => (
                  <button
                    key={level}
                    onClick={() => setInterestLevel(level as InterestLevel)}
                    className={`px-3 py-2 rounded-lg border-2 text-sm font-bold transition-all ${
                      interestLevel === level
                        ? `scale-105 ${
                            level === "HOT"
                              ? "bg-red-100 text-red-700 border-red-300"
                              : level === "WARM"
                              ? "bg-amber-100 text-amber-700 border-amber-300"
                              : "bg-blue-100 text-blue-700 border-blue-300"
                          }`
                        : "bg-white text-gray-600 border-gray-200 hover:border-gray-300"
                    }`}
                  >
                    {level === "HOT"
                      ? "🔥 HOT"
                      : level === "WARM"
                      ? "☀️ WARM"
                      : "❄️ COLD"}
                  </button>
                ))}
              </div>

              {interestLevel !== lead.interest_level && (
                <button
                  onClick={handleActualizarInteres}
                  className="w-full px-4 py-2 bg-blue-600 text-white rounded-lg text-sm font-medium hover:bg-blue-700 transition-colors"
                >
                  Guardar Calificación
                </button>
              )}
            </div>

            {lead.analyzed_at_utc && (
              <p className="text-xs text-gray-500 mt-3">
                Último análisis: {formatTimestamp(lead.analyzed_at_utc)}
              </p>
            )}
          </div>

          {/* Contacto */}
          <div className="mb-6 p-4 bg-gray-50 rounded-lg">
            <h4 className="text-sm font-semibold text-gray-700 mb-3">
              Contacto
            </h4>
            <div className="space-y-3 text-sm">
              <div className="flex items-start gap-3">
                <Phone
                  size={16}
                  className="text-gray-400 mt-0.5 flex-shrink-0"
                />
                <div>
                  <p className="text-gray-500 text-xs mb-1">Teléfono</p>
                  <a
                    href={`tel:${lead.phone_number}`}
                    className="text-blue-600 hover:text-blue-700 font-medium"
                  >
                    {lead.phone_number}
                  </a>
                </div>
              </div>
              {lead.email && (
                <div className="flex items-start gap-3">
                  <Mail
                    size={16}
                    className="text-gray-400 mt-0.5 flex-shrink-0"
                  />
                  <div>
                    <p className="text-gray-500 text-xs mb-1">Email</p>
                    <a
                      href={`mailto:${lead.email}`}
                      className="text-blue-600 hover:text-blue-700 font-medium break-all"
                    >
                      {lead.email}
                    </a>
                  </div>
                </div>
              )}
            </div>
          </div>

          {/* Estado y Fechas */}
          <div className="mb-6 p-4 bg-gray-50 rounded-lg">
            <h4 className="text-sm font-semibold text-gray-700 mb-3">
              Detalles
            </h4>
            <div className="space-y-3">
              <div>
                <span className="text-xs text-gray-500 block mb-1">
                  Estado:
                </span>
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
              </div>

              <div>
                <span className="text-xs text-gray-500 block mb-1">
                  Creado:
                </span>
                <span className="text-sm text-gray-900">
                  {new Date(lead.created_time_utc).toLocaleString("es-PE", {
                    day: "numeric",
                    month: "long",
                    year: "numeric",
                    hour: "2-digit",
                    minute: "2-digit",
                  })}
                </span>
              </div>
            </div>
          </div>

          {/* Tip */}
          <div className="p-4 bg-blue-50 border border-blue-200 rounded-lg">
            <p className="text-xs text-blue-700">
              💡 <strong>Tip:</strong> Los leads con nivel HOT tienen alta
              probabilidad de conversión. Prioriza el seguimiento rápido.
            </p>
          </div>
        </div>
      </div>
    </div>
  );
}
