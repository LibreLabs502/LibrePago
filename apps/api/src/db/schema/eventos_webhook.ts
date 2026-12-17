import {
    pgTable,
    uuid,
    varchar,
    jsonb,
    timestamp
} from "drizzle-orm/pg-core";
import { productos } from "./producto.js";

export const eventos_webhook = pgTable("eventos_webhook", {
    id: uuid("id").defaultRandom().primaryKey(),

    productoId: uuid("producto_id").notNull().references(() => productos.id),

    tipoEvento: varchar("tipo_evento", { length: 100 }).notNull(),

    contenido: jsonb("contenido").notNull(),

    createdAt: timestamp("created_at", { withTimezone: true }).defaultNow().notNull()
})
