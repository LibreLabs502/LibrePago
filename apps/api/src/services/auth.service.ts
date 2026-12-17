import bcrypt from "bcrypt";
import jwt from "jsonwebtoken";

const SALT_ROUNDS = 10;
const JWT_SECRET = process.env.JWT_SECRET || "librepayment-internal-secret-key-change-me";
const JWT_EXPIRES_IN = "8h";

export interface TokenPayload {
    sub: string;
    email: string;
    name: string;
}

export const authService = {
    async hashPassword(password: string): Promise<string> {
        return bcrypt.hash(password, SALT_ROUNDS);
    },

    async verifyPassword(password: string, hash: string): Promise<boolean> {
        return bcrypt.compare(password, hash);
    },

    generateToken(payload: TokenPayload): string {
        return jwt.sign(payload, JWT_SECRET, { expiresIn: JWT_EXPIRES_IN });
    },

    verifyToken(token: string): TokenPayload {
        return jwt.verify(token, JWT_SECRET) as TokenPayload;
    }
};
