import http from 'k6/http';
import { check, sleep } from 'k6';

const url = __ENV.QA_DEMO_URL;
if (!/^http:\/\/127\.0\.0\.1:\d+$/.test(url || '')) {
  throw new Error('Set QA_DEMO_URL to the loopback URL printed by demo_service.py');
}

// A fast error can satisfy a latency gate. Gate business correctness and throughput separately.
export const options = {
  scenarios: {
    smoke: { executor: 'shared-iterations', vus: 1, iterations: 10, maxDuration: '20s' },
  },
  thresholds: {
    checks: ['rate==1'],
    http_req_failed: ['rate==0'],
    'http_req_duration{operation:quote}': ['p(95)<500'],
    iterations: ['count==10'],
  },
};

function hasExpectedCredit(response) {
  if (response.status !== 200) return false;
  try {
    return response.json('credit_minor') === 2400;
  } catch {
    // Count malformed 200 responses as failed business checks in the k6 summary.
    return false;
  }
}

export default function () {
  const response = http.get(url + '/quote?minutes=1441', {
    tags: { operation: 'quote' }, timeout: '2s',
  });
  check(response, {
    'quote returns HTTP 200': (r) => r.status === 200,
    'credit is 2400 minor units': hasExpectedCredit,
  });
  sleep(0.1);
}
