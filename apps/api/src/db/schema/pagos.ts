import {
    pgTable,
    uuid,
    integer,
    varchar,
    text,
    timestamp,
} from "drizzle-orm/pg-core";
import { suscripciones } from "./suscripciones.js";
import { users } from "./user.js";


export const pagos = pgTable("pagos", {
    id: uuid("id").defaultRandom().primaryKey(),

    suscripcionId: uuid("suscripcion_id").notNull().references(() => suscripciones.id),

    monto: integer("monto"),

    moneda: varchar("moneda", { length: 3 }).notNull(),

    metodoPago: varchar("metodo_pago", { length: 30 }).notNull(),

    referencia: varchar("referencia", { length: 25 }).notNull(),

    estado: varchar("estado", { length: 30 }).notNull(),

    revisadoPor: uuid("revisado_por").references(() => users.id),

    revisadoEn: timestamp("revisado_en", { withTimezone: true }),

    motivoRechazo: text("motivo_rechazo"),

    createdAt: timestamp("created_at", { withTimezone: true }).defaultNow().notNull(),

    updatedAt: timestamp("updated_at", { withTimezone: true }).defaultNow().notNull()
})
