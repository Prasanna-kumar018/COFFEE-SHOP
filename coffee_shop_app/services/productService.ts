import { Product } from "../types/types";
import { supabase } from "../config/supabaseConfig";
const fetchProducts = async (): Promise<Product[]> => {
  const { data, error } = await supabase.from("products").select("*");

  if (error) {
    console.error("Error fetching products:", error.message);
    return [];
  }

  return data || [];
};

export { fetchProducts };
