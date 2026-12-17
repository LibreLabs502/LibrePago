import {
    pgTable,
    uuid,
    varchar,
    timestamp,
} from "drizzle-orm/pg-core";
import { cliente } from "./clientes.js";
import { planes } from "./planes.js";

export const suscripciones =  pgTable("suscripciones", {
    id: uuid("id").defaultRandom().primaryKey(),

    clienteId: uuid("cliente_id").notNull().references(() => cliente.id),

    planId: uuid("plan_id").notNull().references(() => planes.id),

    identificadorExterno: varchar("identificador_externo", { length: 255 }).notNull(),

    estado: varchar("estado", { length: 30 }),

    periodoInicio: timestamp("periodo_inicio", { withTimezone: true }).defaultNow().notNull(),

    pruebaFinalizaEn: timestamp("prueba_finaliza_en", { withTimezone: true }),

    graciaFinalizaEn: timestamp("gracia_finaliza_en", { withTimezone: true }),

    canceladaEn: timestamp("cancelada_en", { withTimezone: true }),

    createdAt: timestamp("created_at", { withTimezone: true }).defaultNow().notNull(),

    updatedAt: timestamp("updated_at", { withTimezone: true }).defaultNow().notNull(),
})
