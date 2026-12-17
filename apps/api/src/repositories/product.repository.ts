import { eq } from "drizzle-orm";
import { db } from "../db/client.js";
import { productos } from "../db/schema/producto.js";
import type { CreateProductDTO, UpdateProductDTO } from "../dtos/index.js";

export type ProductSelect = typeof productos.$inferSelect;
export type ProductInsert = typeof productos.$inferInsert;

export class ProductRepository {
    async findById(id: string): Promise<ProductSelect | null> {
        const result = await db.select().from(productos).where(eq(productos.id, id)).limit(1);
        return result[0] ?? null;
    }

    async findAll(): Promise<ProductSelect[]> {
        return await db.select().from(productos);
    }

    async findByName(name: string): Promise<ProductSelect[]> {
        return await db.select().from(productos).where(eq(productos.name, name));
    }

    async create(data: CreateProductDTO): Promise<ProductSelect> {
        const result = await db.insert(productos).values(data).returning();
        return result[0]!;
    }

    async update(id: string, data: UpdateProductDTO): Promise<ProductSelect | null> {
        const result = await db
            .update(productos)
            .set({
                ...data,
                updatedAt: new Date(),
            })
            .where(eq(productos.id, id))
            .returning();
        return result[0] ?? null;
    }

    async delete(id: string): Promise<boolean> {
        const result = await db.delete(productos).where(eq(productos.id, id)).returning({ id: productos.id });
        return result.length > 0;
    }
}

export const productRepository = new ProductRepository();
