import numpy as np

invoice_amounts = np.array([
    1200,
    5400,
    9800,
    15000,
    28000,
    43000,
    12000,
    7000,
    51000,
    9500
])

print(invoice_amounts)

print(invoice_amounts.shape)

print(invoice_amounts.ndim)

print(invoice_amounts.dtype)

print(invoice_amounts[3])

print(invoice_amounts[2:7])

print(invoice_amounts[invoice_amounts > 10000])

processing_fee = invoice_amounts + 500

print(processing_fee)

gst_invoice = invoice_amounts * 1.18

print(gst_invoice)
