import React from 'react'
import { NavigationContainer } from '@react-navigation/native'
import { createNativeStackNavigator } from '@react-navigation/native-stack'
import AuthScreen from './src/screens/AuthScreen'
import RecordScreen from './src/screens/RecordScreen'
import MeetingScreen from './src/screens/MeetingScreen'

const Stack = createNativeStackNavigator()
export default function App(){
  return (
    <NavigationContainer>
      <Stack.Navigator>
        <Stack.Screen name="Auth" component={AuthScreen} />
        <Stack.Screen name="Record" component={RecordScreen} />
        <Stack.Screen name="Meeting" component={MeetingScreen} />
      </Stack.Navigator>
    </NavigationContainer>
  )
}
