import React, { useState } from 'react';
import { SafeAreaView, View, Text, TouchableOpacity, ScrollView, StyleSheet, StatusBar } from 'react-native';

import Ejercicio01 from './ejercicios/Ejercicio01_HolaMundo';
import Ejercicio02 from './ejercicios/Ejercicio02_Contador';
import Ejercicio03 from './ejercicios/Ejercicio03_ListaTareas';
import Ejercicio04 from './ejercicios/Ejercicio04_Login';
import Ejercicio05 from './ejercicios/Ejercicio05_BuscadorFlatList';
import Ejercicio06 from './ejercicios/Ejercicio06_Temporizador';
import Ejercicio07 from './ejercicios/Ejercicio07_ConsumoAPI';
import Ejercicio08 from './ejercicios/Ejercicio08_ConversorTemperatura';
import Ejercicio09 from './ejercicios/Ejercicio09_TemaOscuro';
import Ejercicio10 from './ejercicios/Ejercicio10_Calculadora';

const EJERCICIOS = [
  { titulo: '01 · Hola Mundo y estilos', Componente: Ejercicio01 },
  { titulo: '02 · Contador (useState)', Componente: Ejercicio02 },
  { titulo: '03 · Lista de tareas', Componente: Ejercicio03 },
  { titulo: '04 · Login con validación', Componente: Ejercicio04 },
  { titulo: '05 · Buscador con FlatList', Componente: Ejercicio05 },
  { titulo: '06 · Temporizador (useEffect)', Componente: Ejercicio06 },
  { titulo: '07 · Consumo de API (fetch)', Componente: Ejercicio07 },
  { titulo: '08 · Conversor de temperatura', Componente: Ejercicio08 },
  { titulo: '09 · Tema oscuro/claro', Componente: Ejercicio09 },
  { titulo: '10 · Calculadora', Componente: Ejercicio10 },
];

export default function App() {
  const [actual, setActual] = useState(null);

  if (actual !== null) {
    const { Componente, titulo } = EJERCICIOS[actual];
    return (
      <SafeAreaView style={styles.safe}>
        <View style={styles.barra}>
          <TouchableOpacity onPress={() => setActual(null)}>
            <Text style={styles.volver}>← Menú</Text>
          </TouchableOpacity>
          <Text style={styles.tituloBarra}>{titulo}</Text>
        </View>
        <View style={{ flex: 1 }}>
          <Componente />
        </View>
      </SafeAreaView>
    );
  }

  return (
    <SafeAreaView style={styles.safe}>
      <ScrollView contentContainerStyle={styles.menu}>
        <Text style={styles.titulo}>Ejercicios resueltos de React Native</Text>
        {EJERCICIOS.map((e, i) => (
          <TouchableOpacity key={e.titulo} style={styles.item} onPress={() => setActual(i)}>
            <Text style={styles.itemTexto}>{e.titulo}</Text>
          </TouchableOpacity>
        ))}
      </ScrollView>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  safe: { flex: 1, backgroundColor: '#f5f5f7', paddingTop: StatusBar.currentHeight || 0 },
  menu: { padding: 20 },
  titulo: { fontSize: 22, fontWeight: 'bold', marginBottom: 16 },
  item: { backgroundColor: '#fff', padding: 16, borderRadius: 10, marginBottom: 10, elevation: 2 },
  itemTexto: { fontSize: 16 },
  barra: { flexDirection: 'row', alignItems: 'center', padding: 14, backgroundColor: '#fff' },
  volver: { color: '#0a84ff', fontSize: 16, marginRight: 16 },
  tituloBarra: { fontSize: 16, fontWeight: '600' },
});
