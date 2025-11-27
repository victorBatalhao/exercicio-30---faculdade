# API legado
class LegacyInvoice:
    def __init__(self, invoiceId, amount, currency, status):
        self.invoiceId = invoiceId
        self.amount = amount
        self.currency = currency
        self.status = status


# Anti-Corruption Layer
class InvoiceAdapter:
    @staticmethod
    def to_new_system(legacy_invoice):
        return {
            "id": legacy_invoice.invoiceId,
            "total": f"{legacy_invoice.amount} {legacy_invoice.currency}",
            "status": legacy_invoice.status
        }


# Teste
legacy = LegacyInvoice("F123", 500, "BRL", "Paid")
novo = InvoiceAdapter.to_new_system(legacy)

print(novo)
