import {
    pgTable,
    uuid,
    varchar,
    timestamp,
    boolean,
} from "drizzle-orm/pg-core";

export const productos = pgTable("productos", {
    id: uuid("id").defaultRandom().primaryKey(),

    name: varchar("name", { length: 255 }).notNull(),

    slug: varchar("slug", { length: 255 }).notNull().unique(),

    isActive: boolean("is_active").default(true).notNull(),

    apiUrl: varchar("api_url", { length: 500 }).notNull(),

    apiKey: varchar("api_key", { length: 512 }).notNull(),

    createdAt: timestamp("created_at", {
        withTimezone: true,
    }).defaultNow().notNull(),

    updatedAt: timestamp("updated_at", {
        withTimezone: true,
    }).defaultNow().notNull(),
});
