import { eq } from "drizzle-orm";
import { db } from "../db/client.js";
import { users } from "../db/schema/user.js";
import type { CreateUserDTO, UpdateUserDTO } from "../dtos/index.js";

export type UserSelect = typeof users.$inferSelect;
export type UserInsert = typeof users.$inferInsert;

export class UserRepository {
    async findById(id: string): Promise<UserSelect | null> {
        const result = await db.select().from(users).where(eq(users.id, id)).limit(1);
        return result[0] ?? null;
    }

    async findByEmail(email: string): Promise<UserSelect | null> {
        const result = await db.select().from(users).where(eq(users.email, email)).limit(1);
        return result[0] ?? null;
    }

    async findAll(): Promise<UserSelect[]> {
        return await db.select().from(users);
    }

    async create(data: CreateUserDTO): Promise<UserSelect> {
        const result = await db.insert(users).values(data).returning();
        return result[0]!;
    }

    async update(id: string, data: UpdateUserDTO): Promise<UserSelect | null> {
        const result = await db
            .update(users)
            .set({
                ...data,
                updatedAt: new Date(),
            })
            .where(eq(users.id, id))
            .returning();
        return result[0] ?? null;
    }

    async delete(id: string): Promise<boolean> {
        const result = await db.delete(users).where(eq(users.id, id)).returning({ id: users.id });
        return result.length > 0;
    }
}

export const userRepository = new UserRepository();
