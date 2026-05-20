import { Component, signal } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { CommonModule } from '@angular/common';
import { IProduct } from './iproduct';

@Component({
  selector: 'app-root',
  imports: [CommonModule],
  templateUrl: './app.html',
  styleUrl: './app.css'
})
export class App {
  //protected readonly title = signal('api');

  constructor(private httpClient:HttpClient){}
  
  url='http://localhost:9000/products'
  products: IProduct[]=[];
  product: IProduct = {id: 0, description: '', manufacturingYear: '', in_stock: ''};

  //Read:get all products
  getAllProducts(){
    this.httpClient.get(this.url).subscribe((pulledData:any)=>{this.products=pulledData});
  }

  //Read:get product with specific id
  getProductById(id:number){
    this.httpClient.get(this.url+"/"+id).subscribe((pulledData:any)=>{this.product=pulledData});
  }

  // Create: Add a new product
  addProduct(newProduct: IProduct) {
    return this.httpClient.post(this.url, newProduct)
      .subscribe((response) => {
        console.log('Created:', response);
        this.products.push(newProduct); // Update local list
      });
  }

  // Delete: Remove a product
  deleteProduct(id: number) {
    return this.httpClient.delete(`${this.url}/${id}`)
      .subscribe(() => {
      console.log('Deleted ID:', id);
      // Remove from local array to update UI
      this.products = this.products.filter((item: IProduct) => item.id !== id);
    });
  }

  // Update: Replace an entire product (PUT)
updateProduct(updatedProduct:IProduct) {
  return this.httpClient.put(`${this.url}`, updatedProduct)
    .subscribe((response) => {
      console.log('Updated:', response);
    });
}

// Patch: Update specific fields only
patchProduct(productId: number, productDescription:string) {
  var body={description:productDescription}
  return this.httpClient.patch(`${this.url}/${productId}`, body)
    .subscribe((response) => {
      console.log('Patched:', response);
    });
}
}