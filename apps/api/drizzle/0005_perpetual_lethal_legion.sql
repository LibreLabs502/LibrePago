ALTER TABLE "cliente" RENAME COLUMN "producto" TO "producto_id";--> statement-breakpoint
ALTER TABLE "cliente" DROP CONSTRAINT "cliente_producto_productos_id_fk";
--> statement-breakpoint
ALTER TABLE "cliente" ALTER COLUMN "id" SET DEFAULT gen_random_uuid();--> statement-breakpoint
ALTER TABLE "cliente" ADD CONSTRAINT "cliente_producto_id_productos_id_fk" FOREIGN KEY ("producto_id") REFERENCES "public"."productos"("id") ON DELETE no action ON UPDATE no action;