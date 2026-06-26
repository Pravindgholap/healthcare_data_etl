from warehouse.export import WarehouseExporter

exporter = WarehouseExporter()

exporter.export_all()

exporter.close()

print("Export completed!")