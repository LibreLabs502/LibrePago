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
    id: uuid("id").defaultRandom().primaryKey(),

    eventoId: uuid("evento_id").notNull().references(() => eventos_webhook.id),

    estado: varchar("estado", { length: 30 }).notNull(),

    intentos: integer("intentos").notNull(),

    codigoRespuesta: integer("codigo_respuesta"),

    proximoIntentoEn: timestamp("proximo_intento_en", { withTimezone: true }).defaultNow().notNull(),

    entregadoEn: timestamp("entregado_en", { withTimezone: true }),

    ultimoError: text("ultimo_error"),

    createdAt: timestamp("created_at", { withTimezone: true }).defaultNow().notNull()
})
