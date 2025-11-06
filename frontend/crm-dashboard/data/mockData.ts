// data/mockData.ts

// Tipos basados en la estructura real del backend
export type InterestLevel = "HOT" | "WARM" | "COLD";
export type LeadStatus = "nuevo" | "en_conversacion" | "calificado" | "cerrado";

export interface Lead {
  id: number;
  name: string | null;
  email: string | null;
  phone_number: string;
  interest_level: InterestLevel | null;
  analyzed_at_utc: string | null;
  status: LeadStatus | string;
  created_time_utc: string;
  lead_resume?: string;
  scoring?: number;
  messages?: Message[];
}

export interface Message {
  id: number;
  lead_id: number;
  text: string;
  timestamp: string;
  sender: "lead" | "assistant" | "client" | "agent"; // se adapta al API
}

export interface FAQ {
  id: number;
  question: string;
  answer: string;
  embedding?: number[];
}

// 🧩 Helper functions
export function getMessagesByLeadId(
  leadId: number,
  messages: Message[]
): Message[] {
  return messages
    .filter((m) => m.lead_id === leadId)
    .sort(
      (a, b) =>
        new Date(a.timestamp).getTime() - new Date(b.timestamp).getTime()
    );
}

export function getLeadById(leadId: number, leads: Lead[]): Lead | undefined {
  return leads.find((l) => l.id === leadId);
}

export function getInterestLevelLabel(level: InterestLevel | null): string {
  if (!level) return "Sin analizar";
  return {
    HOT: "Alto interés",
    WARM: "Interés medio",
    COLD: "Interés bajo",
  }[level];
}

export function getInterestLevelColor(level: InterestLevel | null): string {
  if (!level) return "bg-gray-100 text-gray-700 border-gray-300";
  return {
    HOT: "bg-red-100 text-red-700 border-red-300",
    WARM: "bg-amber-100 text-amber-700 border-amber-300",
    COLD: "bg-blue-100 text-blue-700 border-blue-300",
  }[level];
}

export function getStatusLabel(status: LeadStatus | string): string {
  const map: Record<string, string> = {
    nuevo: "Nuevo",
    en_conversacion: "En conversación",
    calificado: "Calificado",
    cerrado: "Cerrado",
    pending: "Pendiente", // compatibilidad con el backend
  };
  return map[status] || status;
}

export function formatTimestamp(timestamp: string): string {
  const date = new Date(timestamp);
  const now = new Date();
  const diffMs = now.getTime() - date.getTime();
  const diffMins = Math.floor(diffMs / 60000);
  const diffHours = Math.floor(diffMs / 3600000);
  const diffDays = Math.floor(diffMs / 86400000);

  if (diffMins < 1) return "hace un momento";
  if (diffMins < 60) return `hace ${diffMins} min`;
  if (diffHours < 24) return `hace ${diffHours} h`;
  if (diffDays === 1) return "ayer";
  if (diffDays < 7) return `hace ${diffDays} días`;

  return date.toLocaleDateString("es-PE", { day: "numeric", month: "short" });
}
