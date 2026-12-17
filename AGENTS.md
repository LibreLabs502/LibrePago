# AGENTS.md — LibrePago

## 1. Descripción del proyecto

LibrePago es una plataforma interna de administración y gestión financiera desarrollada por LibreLabs.

Su propósito es centralizar la administración de los productos, clientes, suscripciones, pagos, ingresos, gastos y operaciones internas de LibreLabs.

**LibrePago no es un producto comercial ni un SaaS destinado a clientes externos.** Es una herramienta interna para gestionar las operaciones de LibreLabs.

## 2. Contexto de LibreLabs

LibreLabs es una iniciativa de desarrollo de software que busca acercar la tecnología a pequeños negocios y emprendedores mediante soluciones accesibles.

Su lema es:

"La tecnología no debería ser un privilegio de las grandes empresas".

Actualmente, LibreLabs desarrolla productos de software, ofrece servicios de alojamiento y mantenimiento de aplicaciones y también contempla el desarrollo de sistemas a medida.

Entre sus productos se encuentran:

- LibreDrop Cloud: plataforma de tiendas en línea administradas por LibreLabs.
- LibreNexo Cloud: futuro sistema de CRM e inventario.

LibrePago debe permitir administrar estos productos y también las actividades económicas generales de LibreLabs.

## 3. Objetivos de LibrePago

El sistema debe permitir:

- Administrar productos de LibreLabs.
- Registrar y administrar clientes.
- Crear y administrar planes.
- Gestionar suscripciones, períodos de facturación y renovaciones.
- Registrar pagos reportados por los clientes.
- Revisar, aprobar o rechazar pagos manualmente.
- Administrar ingresos y gastos.
- Registrar gastos operativos e infraestructura.
- Administrar colaboradores y sus remuneraciones.
- Consultar reportes financieros y operativos.
- Gestionar eventos y entregas de webhooks.
- Mantener sincronizada la información de los productos conectados.

## 4. Arquitectura general

LibrePago funciona como un centro administrativo centralizado.

Los productos de LibreLabs se comunican con LibrePago mediante una API.

Cada producto debe tener credenciales propias para comunicarse con el servicio.

La comunicación de eventos hacia los productos se realiza mediante webhooks firmados.

Los productos no deben depender de consultar LibrePago en cada operación normal de sus usuarios. Deben mantener su propio estado sincronizado mediante webhooks y mecanismos de reconciliación.

## 5. Flujo de pagos

1. Un cliente realiza un depósito o transferencia bancaria.
2. El cliente reporta el pago desde el producto que utiliza
