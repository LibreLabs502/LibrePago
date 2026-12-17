CREATE TABLE "cliente" (
	"id" uuid PRIMARY KEY NOT NULL,
	"producto" uuid NOT NULL,
	"identificador_externo" varchar NOT NULL,
	"nombre" varchar(255) NOT NULL,
	"correo" varchar(255) NOT NULL,
	"created_at" timestamp with time zone DEFAULT now() NOT NULL,
	"updated_at" timestamp with time zone DEFAULT now() NOT NULL
);
--> statement-breakpoint
CREATE TABLE "planes" (
	"id" uuid PRIMARY KEY NOT NULL,
	"producto_id" uuid NOT NULL,
	"nombre" varchar(255) NOT NULL,
	"slug" varchar NOT NULL,
	"description" text,
	"precio" integer NOT NULL,
	"moneda" varchar(3) NOT NULL,
	"intervalo_facturacion" varchar(20) NOT NULL,
	"dias_prueba" integer NOT NULL,
	"activo" boolean DEFAULT true,
	"created_at" timestamp with time zone DEFAULT now() NOT NULL,
	"updated_at" timestamp with time zone DEFAULT now() NOT NULL
);
--> statement-breakpoint
ALTER TABLE "cliente" ADD CONSTRAINT "cliente_producto_productos_id_fk" FOREIGN KEY ("producto") REFERENCES "public"."productos"("id") ON DELETE no action ON UPDATE no action;--> statement-breakpoint
ALTER TABLE "planes" ADD CONSTRAINT "planes_producto_id_productos_id_fk" FOREIGN KEY ("producto_id") REFERENCES "public"."productos"("id") ON DELETE no action ON UPDATE no action;