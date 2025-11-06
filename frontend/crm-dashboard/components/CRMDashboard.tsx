"use client";

import React, { useState } from "react";
import {
  Home,
  MessageSquare,
  Users,
  Settings,
  Search,
  Plus,
  Phone,
  ChevronDown,
  BarChart3,
} from "lucide-react";

export default function CRMDashboard() {
  const [activeTab, setActiveTab] = useState("leads");
  const [selectedLead, setSelectedLead] = useState(null);
  const [selectedClient, setSelectedClient] = useState(null);

  const leads = [
    {
      id: 1,
      nombre: "Juan Díaz",
      ultimoMensaje: "hace 2 m",
      interes: "Alto",
      telefono: "+51 999 999 999",
      mensaje: "Hola, quisiera saber más sobre el auto Modelo X.",
      tag: "Modelo X",
      fuente: "WhatsApp",
    },
    {
      id: 2,
      nombre: "María Gómez",
      ultimoMensaje: "hace 18 m",
      interes: "Medio",
      telefono: "+51 988 888 888",
      mensaje: "Me interesa el Modelo Y",
      fuente: "Facebook",
    },
    {
      id: 3,
      nombre: "Carlos Rodríguez",
      ultimoMensaje: "hace 16 a",
      interes: "Medio",
      telefono: "+51 977 777 777",
      mensaje: "¿Tienen disponibilidad?",
      fuente: "Instagram",
    },
    {
      id: 4,
      nombre: "Laura Fernández",
      ultimoMensaje: "hace 10 ma",
      interes: "Medio",
      telefono: "+51 966 666 666",
      mensaje: "Precio del Modelo Z",
      fuente: "Web",
    },
    {
      id: 5,
      nombre: "José Perez",
      ultimoMensaje: "hace 6 mai",
      interes: "Medio",
      telefono: "+51 955 555 555",
      mensaje: "Necesito más información",
      fuente: "Llamada",
    },
    {
      id: 6,
      nombre: "Ana Martínez",
      ultimoMensaje: "hace 23 mar",
      interes: "Bajo",
      telefono: "+51 944 444 444",
      mensaje: "Solo estoy mirando",
      fuente: "WhatsApp",
    },
    {
      id: 7,
      nombre: "David Sánchez",
      ultimoMensaje: "30 de mar.",
      interes: "Bajo",
      telefono: "+51 933 333 333",
      mensaje: "Gracias por la info",
      fuente: "Email",
    },
  ];

  const conversations = [
    { id: 1, nombre: "José Martínez", ultimaConversa: "Hace 2 h", score: 8 },
    { id: 2, nombre: "María García", ultimaConversa: "Ayer", score: 9 },
    { id: 3, nombre: "Carlos López", ultimaConversa: "Hace 3 días", score: 5 },
    { id: 4, nombre: "Ana Rodríguez", ultimaConversa: "Hace 5 días", score: 7 },
    {
      id: 5,
      nombre: "David Fernández",
      ultimaConversa: "Hace 1 semana",
      score: 9,
    },
    {
      id: 6,
      nombre: "Laura Sánchez",
      ultimaConversa: "Hace 2 semanas",
      score: 5,
    },
    {
      id: 7,
      nombre: "Jorge Ramírez",
      ultimaConversa: "Hace 3 semanas",
      score: 4,
    },
    { id: 8, nombre: "Sofía Torres", ultimaConversa: "Hace 1 mes", score: 2 },
  ];

  const clients = [
    {
      id: 1,
      nombre: "Ana García",
      iniciales: "AG",
      ultimaConversa: "20 de abril",
      preview: "¿Podría...",
      score: 92,
    },
    {
      id: 2,
      nombre: "Jorge Martínez",
      iniciales: "JM",
      ultimaConversa: "19 de abril",
      preview: "Gracias por la i...",
      score: 86,
    },
    {
      id: 3,
      nombre: "María López",
      iniciales: "ML",
      ultimaConversa: "18 de abril",
      preview: "Perfecto, nos co...",
      score: 78,
    },
    {
      id: 4,
      nombre: "Carlos Sánchez",
      iniciales: "CS",
      ultimaConversa: "17 de abril",
      preview: "¿A qué hora es l...",
      score: 75,
    },
    {
      id: 5,
      nombre: "Laura Ruiz",
      iniciales: "LR",
      ultimaConversa: "15 de abril",
      preview: "Fue un placer ay...",
      score: 72,
    },
    {
      id: 6,
      nombre: "David Fernández",
      iniciales: "DF",
      ultimaConversa: "2 de abril",
      preview: "Aquí tienes la p...",
      score: 68,
    },
  ];

  const getInterestColor = (interes) => {
    if (interes === "Alto") return "bg-emerald-100 text-emerald-700";
    if (interes === "Medio") return "bg-amber-100 text-amber-700";
    return "bg-red-100 text-red-700";
  };

  const getScoreColor = (score) => {
    if (score >= 8) return "bg-emerald-100 text-emerald-700";
    if (score >= 5) return "bg-amber-100 text-amber-700";
    return "bg-red-100 text-red-700";
  };

  const getClientScoreColor = (score) => {
    if (score >= 85) return "bg-emerald-50 border-emerald-200";
    if (score >= 70) return "bg-amber-50 border-amber-200";
    return "bg-red-50 border-red-200";
  };

  return (
    <div className="flex h-screen bg-gray-50">
      {/* Sidebar */}
      <div className="w-60 bg-gray-800 text-white flex flex-col">
        <div className="p-6">
          <div className="w-48 h-20 bg-gray-700 rounded flex items-center justify-center text-sm">
            Logo
          </div>
        </div>

        <nav className="flex-1">
          <button
            onClick={() => setActiveTab("inicio")}
            className={`w-full flex items-center gap-3 px-6 py-3 transition-colors ${
              activeTab === "inicio"
                ? "bg-gray-700 text-white"
                : "text-gray-300 hover:bg-gray-700"
            }`}
          >
            <Home size={20} />
            <span>Inicio</span>
          </button>

          <button
            onClick={() => setActiveTab("conversaciones")}
            className={`w-full flex items-center gap-3 px-6 py-3 transition-colors ${
              activeTab === "conversaciones"
                ? "bg-gray-700 text-white"
                : "text-gray-300 hover:bg-gray-700"
            }`}
          >
            <MessageSquare size={20} />
            <span>Conversaciones</span>
          </button>

          <button
            onClick={() => setActiveTab("leads")}
            className={`w-full flex items-center gap-3 px-6 py-3 transition-colors ${
              activeTab === "leads"
                ? "bg-gray-700 text-white"
                : "text-gray-300 hover:bg-gray-700"
            }`}
          >
            <Users size={20} />
            <span>Leads</span>
          </button>

          <button
            onClick={() => setActiveTab("clientes")}
            className={`w-full flex items-center gap-3 px-6 py-3 transition-colors ${
              activeTab === "clientes"
                ? "bg-gray-700 text-white"
                : "text-gray-300 hover:bg-gray-700"
            }`}
          >
            <Users size={20} />
            <span>Clientes</span>
          </button>

          <button
            onClick={() => setActiveTab("reportes")}
            className={`w-full flex items-center gap-3 px-6 py-3 transition-colors ${
              activeTab === "reportes"
                ? "bg-gray-700 text-white"
                : "text-gray-300 hover:bg-gray-700"
            }`}
          >
            <BarChart3 size={20} />
            <span>Reportes</span>
          </button>
        </nav>

        <button className="flex items-center gap-3 px-6 py-4 text-gray-300 hover:bg-gray-700 transition-colors">
          <Settings size={20} />
          <span>Ajustes</span>
        </button>
      </div>

      {/* Main Content */}
      <div className="flex-1 flex flex-col overflow-hidden">
        {/* Leads View */}
        {activeTab === "leads" && (
          <>
            {/* Header */}
            <div className="bg-white border-b px-8 py-6">
              <div className="flex items-center justify-between mb-6">
                <h1 className="text-3xl font-bold text-gray-900">Leads</h1>
                <div className="flex items-center gap-4">
                  <div className="relative">
                    <Search
                      className="absolute left-3 top-1/2 -translate-y-1/2 text-gray-400"
                      size={20}
                    />
                    <input
                      type="text"
                      placeholder="Buscar..."
                      className="pl-10 pr-4 py-2 border border-gray-300 rounded-lg w-64 focus:outline-none focus:ring-2 focus:ring-blue-500"
                    />
                  </div>
                  <button className="flex items-center gap-2 px-4 py-2 bg-gray-100 text-gray-700 rounded-lg hover:bg-gray-200 transition-colors font-medium">
                    <Plus size={20} />
                    Nuevo Lead
                  </button>
                </div>
              </div>

              <div className="flex gap-4">
                <button className="flex items-center gap-2 px-4 py-2 border border-gray-300 rounded-lg hover:bg-gray-50 transition-colors">
                  <span>Último mensaje</span>
                  <ChevronDown size={16} />
                </button>
                <button className="flex items-center gap-2 px-4 py-2 border border-gray-300 rounded-lg hover:bg-gray-50 transition-colors">
                  <span>Últimos 30 días</span>
                  <ChevronDown size={16} />
                </button>
              </div>
            </div>

            <div className="flex-1 flex overflow-hidden">
              {/* Leads Table */}
              <div className="flex-1 overflow-auto">
                <table className="w-full">
                  <thead className="bg-gray-50 sticky top-0">
                    <tr className="text-left">
                      <th className="px-8 py-4 font-semibold text-gray-700">
                        Nombre
                      </th>
                      <th className="px-8 py-4 font-semibold text-gray-700">
                        Último mensaje
                      </th>
                      <th className="px-8 py-4 font-semibold text-gray-700">
                        Interés
                      </th>
                    </tr>
                  </thead>
                  <tbody className="bg-white">
                    {leads.map((lead) => (
                      <tr
                        key={lead.id}
                        onClick={() => setSelectedLead(lead)}
                        className={`border-b hover:bg-gray-50 cursor-pointer transition-colors ${
                          selectedLead?.id === lead.id ? "bg-blue-50" : ""
                        }`}
                      >
                        <td className="px-8 py-4 font-medium text-gray-900">
                          {lead.nombre}
                        </td>
                        <td className="px-8 py-4 text-gray-600">
                          {lead.ultimoMensaje}
                        </td>
                        <td className="px-8 py-4">
                          <span
                            className={`px-3 py-1 rounded-full text-sm font-medium ${getInterestColor(
                              lead.interes
                            )}`}
                          >
                            {lead.interes}
                          </span>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>

              {/* Lead Detail Panel */}
              {selectedLead && (
                <div className="w-96 bg-white border-l overflow-auto">
                  <div className="p-6">
                    <div className="flex items-center justify-between mb-6">
                      <h2 className="text-xl font-bold text-gray-900">
                        Visor del lead
                      </h2>
                    </div>

                    <div className="flex items-start gap-4 mb-6">
                      <div className="w-12 h-12 bg-gray-300 rounded-full flex items-center justify-center text-white font-semibold">
                        {selectedLead.nombre.charAt(0)}
                      </div>
                      <div className="flex-1">
                        <div className="flex items-center gap-3 mb-1">
                          <h3 className="text-lg font-bold text-gray-900">
                            {selectedLead.nombre}
                          </h3>
                          <span
                            className={`px-2 py-1 rounded text-xs font-semibold ${getInterestColor(
                              selectedLead.interes
                            )}`}
                          >
                            {selectedLead.interes}
                          </span>
                        </div>
                        <p className="text-sm text-gray-600">
                          {selectedLead.telefono}
                        </p>
                      </div>
                    </div>

                    <p className="text-sm text-gray-500 mb-4">
                      hace 2 minutos •
                    </p>

                    <button className="flex items-center gap-2 text-gray-700 mb-6 hover:text-gray-900 transition-colors">
                      <Phone size={18} />
                      <span className="text-sm">Contactos</span>
                    </button>

                    <div className="bg-gray-50 rounded-lg p-4 mb-4">
                      <p className="text-gray-900 mb-3">
                        {selectedLead.mensaje}
                      </p>
                      <span className="inline-block px-3 py-1 bg-blue-500 text-white rounded text-sm">
                        {selectedLead.tag}
                      </span>
                    </div>

                    <p className="text-sm text-gray-500 mb-4">
                      Lead generado po: {selectedLead.fuente}
                    </p>

                    <button className="w-full flex items-center justify-center gap-2 px-4 py-3 border border-gray-300 rounded-lg hover:bg-gray-50 transition-colors font-medium">
                      <MessageSquare size={18} />
                      Ver conversación
                    </button>
                  </div>
                </div>
              )}
            </div>
          </>
        )}

        {/* Conversaciones View */}
        {activeTab === "conversaciones" && (
          <div className="flex-1 flex overflow-hidden">
            <div className="w-96 bg-white border-r flex flex-col">
              <div className="p-6 border-b">
                <div className="flex items-center gap-4 mb-4">
                  <span className="text-sm font-medium text-gray-700">
                    Filtrar por
                  </span>
                  <button className="flex items-center gap-2 px-4 py-2 border border-gray-300 rounded-lg hover:bg-gray-50 transition-colors text-sm">
                    <span>Todos</span>
                    <ChevronDown size={16} />
                  </button>
                  <button className="flex items-center gap-2 px-4 py-2 border border-gray-300 rounded-lg hover:bg-gray-50 transition-colors text-sm">
                    <span>Todas</span>
                    <ChevronDown size={16} />
                  </button>
                </div>
                <button className="px-4 py-2 border border-gray-300 rounded-lg hover:bg-gray-50 transition-colors text-sm">
                  Exportar
                </button>
              </div>

              <div className="p-6 border-b">
                <h2 className="text-lg font-bold text-gray-900 mb-4">
                  Clientes
                </h2>
              </div>

              <div className="flex-1 overflow-auto">
                {conversations.map((conv) => (
                  <div
                    key={conv.id}
                    onClick={() => setSelectedClient(conv)}
                    className={`p-4 border-b hover:bg-gray-50 cursor-pointer transition-colors ${
                      selectedClient?.id === conv.id ? "bg-blue-50" : ""
                    }`}
                  >
                    <div className="flex items-center justify-between mb-1">
                      <h3 className="font-semibold text-gray-900">
                        {conv.nombre}
                      </h3>
                      <span
                        className={`w-8 h-8 rounded-full flex items-center justify-center text-sm font-bold ${getScoreColor(
                          conv.score
                        )}`}
                      >
                        {conv.score}
                      </span>
                    </div>
                    <p className="text-sm text-gray-600">
                      Última conversa ción: {conv.ultimaConversa}
                    </p>
                  </div>
                ))}
              </div>
            </div>

            <div className="flex-1 bg-white flex items-center justify-center">
              {selectedClient ? (
                <div className="text-center p-8">
                  <div className="w-16 h-16 bg-amber-100 text-amber-700 rounded-full flex items-center justify-center text-2xl font-bold mb-4 mx-auto">
                    {selectedClient.score}
                  </div>
                  <h2 className="text-2xl font-bold text-gray-900 mb-4">
                    {selectedClient.nombre}
                  </h2>
                  <div className="bg-gray-50 rounded-lg p-6 max-w-md mx-auto">
                    <h3 className="font-semibold text-gray-900 mb-2">
                      Última conversación
                    </h3>
                    <p className="text-gray-600">
                      Enviado presupuesto actualizado.
                    </p>
                  </div>
                </div>
              ) : (
                <p className="text-gray-400">
                  Selecciona un cliente para ver los detalles
                </p>
              )}
            </div>
          </div>
        )}

        {/* Clientes View */}
        {activeTab === "clientes" && (
          <div className="flex-1 overflow-auto">
            <div className="bg-white border-b px-8 py-6">
              <div className="flex items-center justify-between mb-6">
                <h1 className="text-3xl font-bold text-gray-900">Clientes</h1>
                <div className="flex items-center gap-4">
                  <span className="text-sm font-medium text-gray-600">
                    Usuario
                  </span>
                  <span className="text-sm text-gray-600">Apellido</span>
                  <div className="w-10 h-10 bg-blue-600 rounded-full flex items-center justify-center text-white font-bold">
                    UA
                  </div>
                </div>
              </div>

              <div className="relative mb-6">
                <Search
                  className="absolute left-3 top-1/2 -translate-y-1/2 text-gray-400"
                  size={20}
                />
                <input
                  type="text"
                  placeholder="Buscar"
                  className="pl-10 pr-4 py-3 bg-gray-50 border-0 rounded-lg w-full focus:outline-none focus:ring-2 focus:ring-blue-500"
                />
              </div>
            </div>

            <div className="px-8 py-6">
              <table className="w-full">
                <thead className="border-b">
                  <tr className="text-left">
                    <th className="pb-4 font-semibold text-gray-700">Nombre</th>
                    <th className="pb-4 font-semibold text-gray-700">
                      Última conversación
                    </th>
                    <th className="pb-4 font-semibold text-gray-700 text-right">
                      Score
                    </th>
                  </tr>
                </thead>
                <tbody>
                  {clients.map((client) => (
                    <tr
                      key={client.id}
                      className="border-b hover:bg-gray-50 transition-colors"
                    >
                      <td className="py-4">
                        <div className="flex items-center gap-3">
                          <div
                            className={`w-10 h-10 rounded-full flex items-center justify-center text-sm font-semibold ${
                              client.iniciales === "JM"
                                ? "bg-blue-600 text-white"
                                : client.iniciales === "LR"
                                ? "bg-teal-600 text-white"
                                : "bg-gray-200 text-gray-700"
                            }`}
                          >
                            {client.iniciales}
                          </div>
                          <span className="font-medium text-gray-900">
                            {client.nombre}
                          </span>
                        </div>
                      </td>
                      <td className="py-4">
                        <div>
                          <span className="text-gray-900">
                            {client.ultimaConversa}
                          </span>
                          <span className="text-gray-500 ml-2">
                            {client.preview}
                          </span>
                        </div>
                      </td>
                      <td className="py-4 text-right">
                        <span
                          className={`inline-flex items-center justify-center w-12 h-12 rounded-lg border-2 font-bold text-lg ${getClientScoreColor(
                            client.score
                          )}`}
                        >
                          {client.score}
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}

        {/* Other Views */}
        {(activeTab === "inicio" || activeTab === "reportes") && (
          <div className="flex-1 flex items-center justify-center bg-white">
            <div className="text-center">
              <h2 className="text-2xl font-bold text-gray-900 mb-2">
                {activeTab === "inicio" ? "Inicio" : "Reportes"}
              </h2>
              <p className="text-gray-500">Esta sección está en desarrollo</p>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
