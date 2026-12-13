import express, { type Express, type Request, type Response } from "express";
import morgan from "morgan";

const app: Express = express();

// MIDDLEWARE
app.use(morgan("dev"));

// RUTAS
app.get("/", (_req: Request, res: Response) => {
    res.json({
        mensaje: "LibrePago API",
        status: "running"
    });
});

export default app;
