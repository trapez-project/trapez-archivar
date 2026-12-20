import js from '@eslint/js'
import globals from 'globals'
import tseslint from 'typescript-eslint'

export default tseslint.config(
  { ignores: ['node_modules', 'dist'] },
  js.configs.recommended,
  ...tseslint.configs.recommended,
  {
    files: ['**/*.ts'],
    languageOptions: { ecmaVersion: 2023, globals: globals.node },
    rules: {
      // This is a server. Anything from the browser side of Trapez that
      // turns up here arrived by mistake.
      'no-restricted-imports': [
        'error',
        {
          paths: [
            { name: 'react', message: 'The archivar has no screen.' },
            { name: 'react-dom', message: 'The archivar has no screen.' },
          ],
        },
      ],
      'no-restricted-globals': [
        'error',
        { name: 'window', message: 'The archivar runs in Node.' },
        { name: 'document', message: 'The archivar runs in Node.' },
        { name: 'localStorage', message: 'The archivar keeps its credentials where an operator decides.' },
      ],
    },
  },
)
