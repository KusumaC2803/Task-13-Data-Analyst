--Index for region-based queries--
CREATE INDEX IF NOT EXISTS idx_region
ON sales(Region);
--Index for category-based queries--
CREATE INDEX IF NOT EXISTS idx_category
ON sales(Category);
--Index for product name queries--
CREATE INDEX IF NOT EXISTS idx_product_name
ON sales("Product Name");
--Index for order date queries--
CREATE INDEX IF NOT EXISTS idx_order_date
ON sales("Order Date");