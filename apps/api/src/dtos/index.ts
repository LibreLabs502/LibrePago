import { z } from "zod";

// Users DTOs
export const createUserSchema = z.object({
    name: z.string().min(1, "El nombre es obligatorio").max(255),
    email: z.string().email("Correo electrónico inválido").max(255),
    password: z.string().min(8, "La contraseña debe tener al menos 8 caracteres").max(255),
});

export const updateUserSchema = createUserSchema.partial();

export type CreateUserDTO = z.infer<typeof createUserSchema>;
export type UpdateUserDTO = z.infer<typeof updateUserSchema>;


// Products DTOs
export const createProductSchema = z.object({
    name: z.string().min(1, "El nombre es obligatorio").max(255),
    slug: z.string().min(1, "El slug es obligatorio").max(255),
    isActive: z.boolean().optional(),
    apiUrl: z.string().url("URL de API inválida").max(500),
    apiKey: z.string().min(1, "La API key es obligatoria").max(512),
});

export const updateProductSchema = createProductSchema.partial();

export type CreateProductDTO = z.infer<typeof createProductSchema>;
export type UpdateProductDTO = z.infer<typeof updateProductSchema>;


// Clients DTOs
export const createClientSchema = z.object({
    producto_id: z.string().uuid("ID de producto inválido"),
    identificador_externo: z.string().min(1, "El identificador externo es obligatorio"),
    nombre: z.string().min(1, "El nombre es obligatorio").max(255),
    correo: z.string().email("Correo electrónico inválido").max(255),
});

export const updateClientSchema = createClientSchema.partial();

export type CreateClientDTO = z.infer<typeof createClientSchema>;
export type UpdateClientDTO = z.infer<typeof updateClientSchema>;


// Plans DTOs
export const createPlanSchema = z.object({
    producto_id: z.string().uuid("ID de producto inválido"),
    nombre: z.string().min(1, "El nombre es obligatorio").max(255),
    slug: z.string().min(1, "El slug es obligatorio"),
    descripcion: z.string().optional(),
    precio: z.number().int("El precio debe ser un número entero").nonnegative("El precio no puede ser negativo"),
    moneda: z.string().length(3, "La moneda debe ser un código ISO de 3 letras (ej. USD, VES)"),
    intervalo_facturacion: z.string().min(1, "El intervalo de facturación es obligatorio").max(20),
    dias_prueba: z.number().int("Los días de prueba deben ser un número entero").nonnegative(),
    activo: z.boolean().optional(),
});

export const updatePlanSchema = createPlanSchema.partial();

export type CreatePlanDTO = z.infer<typeof createPlanSchema>;
export type UpdatePlanDTO = z.infer<typeof updatePlanSchema>;


// Subscriptions DTOs
export const createSubscriptionSchema = z.object({
    clienteId: z.string().uuid("ID de cliente inválido"),
    planId: z.string().uuid("ID de plan inválido"),
    identificadorExterno: z.string().min(1, "El identificador externo es obligatorio").max(255),
    estado: z.string().max(30).optional(),
    periodoInicio: z.coerce.date().optional(),
    pruebaFinalizaEn: z.coerce.date().optional(),
    graciaFinalizaEn: z.coerce.date().optional(),
    canceladaEn: z.coerce.date().optional(),
});

export const updateSubscriptionSchema = createSubscriptionSchema.partial();

export type CreateSubscriptionDTO = z.infer<typeof createSubscriptionSchema>;
export type UpdateSubscriptionDTO = z.infer<typeof updateSubscriptionSchema>;


// Payments DTOs
export const createPaymentSchema = z.object({
    suscripcionId: z.string().uuid("ID de suscripción inválido"),
    monto: z.number().int("El monto debe ser un número entero").positive("El monto debe ser mayor a cero"),
    moneda: z.string().length(3, "La moneda debe ser un código ISO de 3 letras"),
    metodoPago: z.string().min(1, "El método de pago es obligatorio").max(30),
    referencia: z.string().min(1, "La referencia es obligatoria").max(25),
    estado: z.string().min(1, "El estado es obligatorio").max(30),
    revisadoPor: z.string().uuid("ID de usuario revisor inválido").optional(),
    revisadoEn: z.coerce.date().optional(),
    motivoRechazo: z.string().optional(),
});

export const updatePaymentSchema = createPaymentSchema.partial();

export type CreatePaymentDTO = z.infer<typeof createPaymentSchema>;
export type UpdatePaymentDTO = z.infer<typeof updatePaymentSchema>;


// Webhook Events DTOs
export const createWebhookEventSchema = z.object({
    productoId: z.string().uuid("ID de producto inválido"),
    tipoEvento: z.string().min(1, "El tipo de evento es obligatorio").max(100),
    contenido: z.record(z.string(), z.any()),
});

export type CreateWebhookEventDTO = z.infer<typeof createWebhookEventSchema>;


// Webhook Deliveries DTOs
export const createWebhookDeliverySchema = z.object({
    eventoId: z.string().uuid("ID de evento inválido"),
    estado: z.string().min(1, "El estado es obligatorio").max(30),
    intentos: z.number().int().nonnegative(),
    codigoRespuesta: z.number().int().optional(),
    proximoIntentoEn: z.coerce.date().optional(),
    entregadoEn: z.coerce.date().optional(),
    ultimoError: z.string().optional(),
});

export const updateWebhookDeliverySchema = createWebhookDeliverySchema.partial();

export type CreateWebhookDeliveryDTO = z.infer<typeof createWebhookDeliverySchema>;
export type UpdateWebhookDeliveryDTO = z.infer<typeof updateWebhookDeliverySchema>;
