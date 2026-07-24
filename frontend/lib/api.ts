const API_URL = process.env.NEXT_PUBLIC_API_URL;

export async function getProducts() {
  try {
    console.log('log',`${API_URL}/products`)
    const response = await fetch(`${API_URL}/products`, {
      cache: "no-store",
    });

    if (!response.ok) throw new Error("Failed to fetch products");

    return response.json();
  } catch (error) {
    console.error(
      "[GET_PRODUCTS_ERROR]",
      "Is your API server running and accessible?",
      "URL:",
      `${API_URL}/products`,
      error
    );
    // Return a default value or re-throw to be handled by the caller
    return [];
  }
}

export async function getProduct(id: string) {
  try {
    const response = await fetch(`${API_URL}/products/${id}`, {
      cache: "no-store",
    });

    if (!response.ok) {
      throw new Error("Product not found");
    }

    return response.json();
  } catch (error) {
    console.error(
      "[GET_PRODUCT_ERROR]",
      `Failed to fetch product with id: ${id}`,
      error
    );
    // Returning null allows the calling page to handle the "not found" case.
    return null;
  }
}
