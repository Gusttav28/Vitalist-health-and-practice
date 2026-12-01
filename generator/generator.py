import csv
import numpy
import pandas

class Generator:
    def __init__(self, lot_batches, quality_inspections, customers_complaints):
        self.lot_batches = lot_batches
        self.quality_inspections = quality_inspections
        self.customers_complaints = customers_complaints

    def production_generator(self, num_batches, batches_size): 
        pass
