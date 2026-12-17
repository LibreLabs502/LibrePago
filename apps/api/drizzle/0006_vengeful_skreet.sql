ALTER TABLE "suscripciones" ALTER COLUMN "prueba_finaliza_en" DROP DEFAULT;--> statement-breakpoint
ALTER TABLE "suscripciones" ALTER COLUMN "prueba_finaliza_en" DROP NOT NULL;--> statement-breakpoint
ALTER TABLE "suscripciones" ALTER COLUMN "gracia_finaliza_en" DROP DEFAULT;--> statement-breakpoint
ALTER TABLE "suscripciones" ALTER COLUMN "gracia_finaliza_en" DROP NOT NULL;--> statement-breakpoint
ALTER TABLE "suscripciones" ALTER COLUMN "cancelada_en" DROP DEFAULT;--> statement-breakpoint
ALTER TABLE "suscripciones" ALTER COLUMN "cancelada_en" DROP NOT NULL;--> statement-breakpoint
ALTER TABLE "suscripciones" ALTER COLUMN "updated_at" SET DATA TYPE timestamp with time zone;--> statement-breakpoint
ALTER TABLE "suscripciones" ALTER COLUMN "updated_at" SET DEFAULT now();--> statement-breakpoint
ALTER TABLE "suscripciones" ALTER COLUMN "updated_at" SET NOT NULL;