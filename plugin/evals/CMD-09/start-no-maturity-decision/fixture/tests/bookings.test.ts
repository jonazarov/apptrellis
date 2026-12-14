// REQ-001
import { book } from '../src/bookings';
test('book', () => { expect(book(1, 1)).toBe(true); });
