<template>
  <div class="auth">
    <h2>User Authentication</h2>
    <form @submit.prevent="login">
      <label>Email:</label>
      <input type="email" v-model="email" required />
      <label>Password:</label>
      <input type="password" v-model="password" required />
      <button type="submit">Login</button>
    </form>
    <p v-if="error" class="error">{{ error }}</p>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import { loginUser } from '@/services/api';

const email = ref('');
const password = ref('');
const error = ref('');

const login = async () => {
  try {
    const res = await loginUser(email.value, password.value);
    localStorage.setItem('token', res.access_token);
    window.location.href = '/';
  } catch (e) {
    error.value = 'Login failed. Check credentials.';
    console.error(e);
  }
};
</script>

<style scoped>
.auth {
  padding: 20px;
}
label {
  display: block;
  margin-top: 10px;
}
input {
  width: 100%;
  padding: 5px;
  margin-bottom: 10px;
}
button {
  padding: 5px 10px;
}
.error {
  color: red;
}
</style>
