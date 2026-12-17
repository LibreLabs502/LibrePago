import {
    pgTable,
    uuid,
    varchar,
    integer,
    timestamp,
    text
} from "drizzle-orm/pg-core";
import { eventos_webhook } from "./eventos_webhook.js";

export const entregas_webhook = pgTable("entregas_webhook", {
    id: uuid("id"),

    eventoId: uuid("evento_id").notNull().references(() => eventos_webhook.id),

    estado: varchar("estado", { length: 30 }).notNull(),

    intentos: integer("intentos").notNull(),

    codigoRespuesta: integer("codigo_respuesta").notNull(),

    proximoIntentoEn: timestamp("proximo_intento_en", { withTimezone: true }).defaultNow().notNull(),

    entregadoEn: timestamp("entregado_en", { withTimezone: true }).defaultNow().notNull(),

    ultimoError: timestamp("ultimo_error", { withTimezone: true }).defaultNow(),

    createdAt: timestamp("created_at", { withTimezone: true }).defaultNow().notNull()
})
