import { getProducts } from "@/lib/api";
import ProductCard from "@/components/ProductCard";

export default async function ProductsPage() {
  const products = await getProducts();
  console.log("products", products);
  return (
    <main>
      <h1>Products</h1>

      <div className="gap-4 grid grid-cols-3">
        {products.map((product: any) => (
          <ProductCard key={product.id} product={product} />
        ))}
      </div>
    </main>
  );
}
