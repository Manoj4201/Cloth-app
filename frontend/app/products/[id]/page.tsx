import { getProduct } from "@/lib/api";

export default async function ProductDetail({
  params,
}: {
  params: {
    id: string;
  };
}) {
  const product = await getProduct(params.id);

  return (
    <main>
      <h1>{product.name}</h1>

      <p>{product.description}</p>

      <p>Price: ₹{product.price}</p>

      <button>Add to Cart</button>
    </main>
  );
}
