import "dotenv/config";

import { drizzle } from "drizzle-orm/node-postgres";
import { Pool } from "pg";

const connectionString = process.env.DATABASE_URL;

if (!connectionString) {
    throw new Error("URL de la base de datos no definida");
}

export const pool = new Pool({
    connectionString,
    max: 10
});

export const db = drizzle(pool);
