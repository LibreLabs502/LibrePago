import {
    pgTable,
    uuid,
    varchar,
    timestamp
} from "drizzle-orm/pg-core";

import { productos } from "./producto.js";

export const cliente = pgTable("cliente", {
    id: uuid("id").defaultRandom().primaryKey(),

    producto_id: uuid("producto_id").notNull().references(() => productos.id),

    identificador_externo: varchar("identificador_externo").notNull(),

    nombre: varchar("nombre", { length: 255 }).notNull(),

    correo: varchar("correo", { length: 255 }).notNull(),

    createdAt: timestamp("created_at", { withTimezone: true }).defaultNow().notNull(),

    updatedAt: timestamp("updated_at", { withTimezone: true }).defaultNow().notNull(),
})
