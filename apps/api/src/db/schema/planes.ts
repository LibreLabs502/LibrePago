import { pgTable,
    uuid,
    varchar,
    timestamp,
    boolean,
    integer,
    text} from "drizzle-orm/pg-core";

import { productos } from "./producto.js";

export const planes = pgTable("planes", {
    id: uuid("id").defaultRandom().primaryKey(),

    producto_id: uuid("producto_id").notNull().references(() => productos.id ),

    nombre: varchar("nombre", { length: 255 }).notNull(),

    slug: varchar("slug").notNull().unique(),

    descripcion: text("description"),

    precio: integer("precio").notNull(),

    moneda: varchar("moneda", { length: 3 }).notNull(),

    intervalo_facturacion: varchar("intervalo_facturacion", { length: 20 }).notNull(),

    dias_prueba: integer("dias_prueba").notNull(),

    activo: boolean("activo").default(true),

    createdAt: timestamp("created_at", { withTimezone: true }).notNull().defaultNow(),

    updatedAt: timestamp("updated_at", { withTimezone: true }).notNull().defaultNow()
})
