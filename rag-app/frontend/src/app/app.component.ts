import { Component } from '@angular/core';
import { HttpClient } from '@angular/common/http';

@Component({
  selector: 'app-root',
  templateUrl: './app.component.html'
})
export class AppComponent {
  question: string = '';
  answer: string = '';
  loading: boolean = false;

  constructor(private http: HttpClient) {}

  retrieve() {
    if (!this.question.trim()) return;

    this.loading = true;
    this.answer = '';

    this.http.post<any>('http://api.madonna/query', { question: this.question }).subscribe({
      next: (res) => {
        this.answer = res.answer || 'No answer returned.';
        this.loading = false;
      },
      error: (err) => {
        console.error(err);
        this.answer = 'Error retrieving answer.';
        this.loading = false;
      }
    });
  }
}
