"use client";

import React from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { Home, MessageSquare, Users, Settings, BarChart3 } from "lucide-react";

const menuItems = [
  { id: "inicio", label: "Inicio", icon: Home, href: "/" },
  { id: "leads", label: "Leads", icon: Users, href: "/leads" },
  {
    id: "conversaciones",
    label: "Conversaciones",
    icon: MessageSquare,
    href: "/conversaciones",
  },
  { id: "reportes", label: "Reportes", icon: BarChart3, href: "/reportes" },
];

export default function Sidebar() {
  const pathname = usePathname();

  return (
    <div className="w-60 bg-gray-800 text-white flex flex-col">
      <div className="p-6">
        <div className="w-48 h-20 bg-gray-700 rounded flex items-center justify-center text-sm">
          Logo
        </div>
      </div>

      <nav className="flex-1">
        {menuItems.map((item) => {
          const Icon = item.icon;
          const isActive =
            pathname === item.href || pathname.startsWith(item.href + "/");

          return (
            <Link
              key={item.id}
              href={item.href}
              className={`w-full flex items-center gap-3 px-6 py-3 transition-colors ${
                isActive
                  ? "bg-gray-700 text-white"
                  : "text-gray-300 hover:bg-gray-700"
              }`}
            >
              <Icon size={20} />
              <span>{item.label}</span>
            </Link>
          );
        })}
      </nav>

      <button className="flex items-center gap-3 px-6 py-4 text-gray-300 hover:bg-gray-700 transition-colors">
        <Settings size={20} />
        <span>Ajustes</span>
      </button>
    </div>
  );
}
