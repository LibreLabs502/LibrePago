CREATE TABLE "pagos" (
	"id" uuid DEFAULT gen_random_uuid() NOT NULL,
	"suscripcion_id" uuid NOT NULL,
	"monto" integer,
	"moneda" varchar(3) NOT NULL,
	"metodo_pago" varchar(30) NOT NULL,
	"referencia" varchar(25) NOT NULL,
	"estado" varchar(30) NOT NULL,
	"revisado_por" uuid NOT NULL,
	"revisado_en" timestamp with time zone DEFAULT now() NOT NULL,
	"motivo_rechazo" text NOT NULL,
	"created_at" timestamp DEFAULT now() NOT NULL,
	"updated_at" timestamp with time zone DEFAULT now() NOT NULL
);
--> statement-breakpoint
ALTER TABLE "pagos" ADD CONSTRAINT "pagos_suscripcion_id_suscripciones_id_fk" FOREIGN KEY ("suscripcion_id") REFERENCES "public"."suscripciones"("id") ON DELETE no action ON UPDATE no action;--> statement-breakpoint
ALTER TABLE "pagos" ADD CONSTRAINT "pagos_revisado_por_users_id_fk" FOREIGN KEY ("revisado_por") REFERENCES "public"."users"("id") ON DELETE no action ON UPDATE no action;--> statement-breakpoint
ALTER TABLE "planes" ADD CONSTRAINT "planes_slug_unique" UNIQUE("slug");