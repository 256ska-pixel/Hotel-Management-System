# Hotel Management System — Low-Level Design (LLD)

An object-oriented backend implementation demonstrating clean Low-Level Design principles, SOLID architecture, and modular separation of concerns in Python.

## Design Principles & Patterns Applied

- **Layered Architecture**: Strict decoupling across `Controller`, `Service`, `Repository`, and `Domain Model` layers so business rules remain independent of transport contracts and persistence mechanisms.
- **Dependency Inversion & Injection**: Services depend on abstract repository interfaces (`ABC`) rather than concrete storage implementations, enabling seamless unit testing and extensibility.
- **DTO Pattern (Data Transfer Objects)**: Request and response payloads are isolated from internal domain entities to prevent tight coupling and over-exposure of internal state.
- **Repository Pattern**: Encapsulates data access, ID generation, and query logic behind clean collection-like abstractions.
- **Domain-Driven Exception Handling**: Custom domain exceptions bubble up from the service layer and are translated into standardized response statuses at the controller boundary.
- **Single Responsibility Principle (SRP)**: Dedicated entities and services handle distinct lifecycles—room catalog management, session tracking, multi-room booking aggregation, and tax/charge calculation.

## Class & Component Architecture

```text
[Client / Tests]
       │
       ▼
┌──────────────┐     Request / Response DTOs
│ Controllers  │ ◄──────────────────────────► [DTO Layer]
└──────┬───────┘
       │ Delegates business workflows
       ▼
┌──────────────┐     Domain Exceptions
│   Services   │ ◄──────────────────────────► [Exception Hierarchy]
└──────┬───────┘
       │ Depends on abstractions
       ▼
┌──────────────┐     Manages lifecycle
│ Repositories │ ◄──────────────────────────► [Domain Models & Enums]
└──────────────┘
