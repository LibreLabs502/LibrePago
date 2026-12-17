CREATE TABLE "eventos_webhook" (
	"id" uuid PRIMARY KEY DEFAULT gen_random_uuid() NOT NULL,
	"producto_id" uuid NOT NULL,
	"tipo_evento" varchar(100) NOT NULL,
	"contenido" jsonb NOT NULL,
	"created_at" timestamp with time zone DEFAULT now() NOT NULL
);
--> statement-breakpoint
CREATE TABLE "entregas_webhook" (
	"id" uuid PRIMARY KEY DEFAULT gen_random_uuid() NOT NULL,
	"evento_id" uuid NOT NULL,
	"estado" varchar(30) NOT NULL,
	"intentos" integer NOT NULL,
	"codigo_respuesta" integer,
	"proximo_intento_en" timestamp with time zone DEFAULT now() NOT NULL,
	"entregado_en" timestamp with time zone,
	"ultimo_error" text,
	"created_at" timestamp with time zone DEFAULT now() NOT NULL
);
--> statement-breakpoint
ALTER TABLE "pagos" ADD PRIMARY KEY ("id");--> statement-breakpoint
ALTER TABLE "pagos" ALTER COLUMN "revisado_por" DROP NOT NULL;--> statement-breakpoint
ALTER TABLE "pagos" ALTER COLUMN "revisado_en" DROP DEFAULT;--> statement-breakpoint
ALTER TABLE "pagos" ALTER COLUMN "revisado_en" DROP NOT NULL;--> statement-breakpoint
ALTER TABLE "pagos" ALTER COLUMN "motivo_rechazo" DROP NOT NULL;--> statement-breakpoint
ALTER TABLE "pagos" ALTER COLUMN "created_at" SET DATA TYPE timestamp with time zone;--> statement-breakpoint
ALTER TABLE "pagos" ALTER COLUMN "created_at" SET DEFAULT now();--> statement-breakpoint
ALTER TABLE "eventos_webhook" ADD CONSTRAINT "eventos_webhook_producto_id_productos_id_fk" FOREIGN KEY ("producto_id") REFERENCES "public"."productos"("id") ON DELETE no action ON UPDATE no action;--> statement-breakpoint
ALTER TABLE "entregas_webhook" ADD CONSTRAINT "entregas_webhook_evento_id_eventos_webhook_id_fk" FOREIGN KEY ("evento_id") REFERENCES "public"."eventos_webhook"("id") ON DELETE no action ON UPDATE no action;