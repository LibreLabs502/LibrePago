export interface UserResponse {
    id: string;
    name: string;
    email: string;
    createdAt: Date;
    updatedAt: Date;
}

export interface ProductResponse {
    id: string;
    name: string;
    slug: string;
    isActive: boolean;
    apiUrl: string;
    createdAt: Date;
    updatedAt: Date;
}

export interface ClientResponse {
    id: string;
    producto_id: string;
    identificador_externo: string;
    nombre: string;
    correo: string;
    createdAt: Date;
    updatedAt: Date;
}

export interface PlanResponse {
    id: string;
    producto_id: string;
    nombre: string;
    slug: string;
    descripcion: string | null;
    precio: number;
    moneda: string;
    intervalo_facturacion: string;
    dias_prueba: number;
    activo: boolean | null;
    createdAt: Date;
    updatedAt: Date;
}

export interface SubscriptionResponse {
    id: string;
    clienteId: string;
    planId: string;
    identificadorExterno: string;
    estado: string | null;
    periodoInicio: Date;
    pruebaFinalizaEn: Date | null;
    graciaFinalizaEn: Date | null;
    canceladaEn: Date | null;
    createdAt: Date;
    updatedAt: Date;
}

export interface PaymentResponse {
    id: string;
    suscripcionId: string;
    monto: number | null;
    moneda: string;
    metodoPago: string;
    referencia: string;
    estado: string;
    revisadoPor: string | null;
    revisadoEn: Date | null;
    motivoRechazo: string | null;
    createdAt: Date;
    updatedAt: Date;
}

export interface WebhookEventResponse {
    id: string;
    productoId: string;
    tipoEvento: string;
    contenido: unknown;
    createdAt: Date;
}

export interface WebhookDeliveryResponse {
    id: string;
    eventoId: string;
    estado: string;
    intentos: number;
    codigoRespuesta: number | null;
    proximoIntentoEn: Date;
    entregadoEn: Date | null;
    ultimoError: string | null;
    createdAt: Date;
}

// Serialization functions
export function serializeUser(user: {
    id: string;
    name: string;
    email: string;
    password?: string;
    createdAt: Date;
    updatedAt: Date;
}): UserResponse {
    return {
        id: user.id,
        name: user.name,
        email: user.email,
        createdAt: user.createdAt,
        updatedAt: user.updatedAt,
    };
}

export function serializeProduct(product: {
    id: string;
    name: string;
    slug: string;
    isActive: boolean;
    apiUrl: string;
    apiKey?: string;
    createdAt: Date;
    updatedAt: Date;
}): ProductResponse {
    return {
        id: product.id,
        name: product.name,
        slug: product.slug,
        isActive: product.isActive,
        apiUrl: product.apiUrl,
        createdAt: product.createdAt,
        updatedAt: product.updatedAt,
    };
}

export function serializeClient(client: {
    id: string;
    producto_id: string;
    identificador_externo: string;
    nombre: string;
    correo: string;
    createdAt: Date;
    updatedAt: Date;
}): ClientResponse {
    return {
        id: client.id,
        producto_id: client.producto_id,
        identificador_externo: client.identificador_externo,
        nombre: client.nombre,
        correo: client.correo,
        createdAt: client.createdAt,
        updatedAt: client.updatedAt,
    };
}

export function serializePlan(plan: {
    id: string;
    producto_id: string;
    nombre: string;
    slug: string;
    descripcion: string | null;
    precio: number;
    moneda: string;
    intervalo_facturacion: string;
    dias_prueba: number;
    activo: boolean | null;
    createdAt: Date;
    updatedAt: Date;
}): PlanResponse {
    return {
        id: plan.id,
        producto_id: plan.producto_id,
        nombre: plan.nombre,
        slug: plan.slug,
        descripcion: plan.descripcion,
        precio: plan.precio,
        moneda: plan.moneda,
        intervalo_facturacion: plan.intervalo_facturacion,
        dias_prueba: plan.dias_prueba,
        activo: plan.activo,
        createdAt: plan.createdAt,
        updatedAt: plan.updatedAt,
    };
}

export function serializeSubscription(subscription: {
    id: string;
    clienteId: string;
    planId: string;
    identificadorExterno: string;
    estado: string | null;
    periodoInicio: Date;
    pruebaFinalizaEn: Date | null;
    graciaFinalizaEn: Date | null;
    canceladaEn: Date | null;
    createdAt: Date;
    updatedAt: Date;
}): SubscriptionResponse {
    return {
        id: subscription.id,
        clienteId: subscription.clienteId,
        planId: subscription.planId,
        identificadorExterno: subscription.identificadorExterno,
        estado: subscription.estado,
        periodoInicio: subscription.periodoInicio,
        pruebaFinalizaEn: subscription.pruebaFinalizaEn,
        graciaFinalizaEn: subscription.graciaFinalizaEn,
        canceladaEn: subscription.canceladaEn,
        createdAt: subscription.createdAt,
        updatedAt: subscription.updatedAt,
    };
}

export function serializePayment(payment: {
    id: string;
    suscripcionId: string;
    monto: number | null;
    moneda: string;
    metodoPago: string;
    referencia: string;
    estado: string;
    revisadoPor: string | null;
    revisadoEn: Date | null;
    motivoRechazo: string | null;
    createdAt: Date;
    updatedAt: Date;
}): PaymentResponse {
    return {
        id: payment.id,
        suscripcionId: payment.suscripcionId,
        monto: payment.monto,
        moneda: payment.moneda,
        metodoPago: payment.metodoPago,
        referencia: payment.referencia,
        estado: payment.estado,
        revisadoPor: payment.revisadoPor,
        revisadoEn: payment.revisadoEn,
        motivoRechazo: payment.motivoRechazo,
        createdAt: payment.createdAt,
        updatedAt: payment.updatedAt,
    };
}

export function serializeWebhookEvent(event: {
    id: string;
    productoId: string;
    tipoEvento: string;
    contenido: unknown;
    createdAt: Date;
}): WebhookEventResponse {
    return {
        id: event.id,
        productoId: event.productoId,
        tipoEvento: event.tipoEvento,
        contenido: event.contenido,
        createdAt: event.createdAt,
    };
}

export function serializeWebhookDelivery(delivery: {
    id: string;
    eventoId: string;
    estado: string;
    intentos: number;
    codigoRespuesta: number | null;
    proximoIntentoEn: Date;
    entregadoEn: Date | null;
    ultimoError: string | null;
    createdAt: Date;
}): WebhookDeliveryResponse {
    return {
        id: delivery.id,
        eventoId: delivery.eventoId,
        estado: delivery.estado,
        intentos: delivery.intentos,
        codigoRespuesta: delivery.codigoRespuesta,
        proximoIntentoEn: delivery.proximoIntentoEn,
        entregadoEn: delivery.entregadoEn,
        ultimoError: delivery.ultimoError,
        createdAt: delivery.createdAt,
    };
}
