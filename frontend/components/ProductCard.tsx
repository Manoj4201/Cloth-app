import Link from "next/link";

export default function ProductCard({ product }: { product: any }) {
  return (
    <div className="p-4 border">
      <h2>{product.name}</h2>

      <p>₹{product.price}</p>

      <Link href={`/products/${product.id}`}>View</Link>
    </div>
  );
}
